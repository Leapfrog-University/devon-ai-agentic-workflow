package handlers

import (
	"context"
	"encoding/json"
	"fmt"
	"net/http"
	"os"
	"strconv"
	"strings"

	"github.com/gin-gonic/gin"
	"github.com/jackc/pgx/v5/pgxpool"
	"menu-service/internal/models"
)

type MenuHandler struct {
	DB *pgxpool.Pool
}

func NewMenuHandler(db *pgxpool.Pool) *MenuHandler {
	return &MenuHandler{DB: db}
}

// GET /api/v1/menus — list all available menu items
func (h *MenuHandler) GetMenuItems(c *gin.Context) {
	rows, err := h.DB.Query(context.Background(),
		"SELECT id, name, COALESCE(description, ''), price, COALESCE(category_id, ''), availability_status FROM menu_items WHERE availability_status = 'available'")
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to query menu items"})
		return
	}
	defer rows.Close()

	var items []models.MenuItem
	for rows.Next() {
		var item models.MenuItem
		if err := rows.Scan(&item.ID, &item.Name, &item.Description, &item.Price, &item.CategoryID, &item.AvailabilityStatus); err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to scan row"})
			return
		}
		items = append(items, item)
	}
	c.JSON(http.StatusOK, items)
}

// POST /api/v1/menus — create a new menu item
func (h *MenuHandler) CreateMenuItem(c *gin.Context) {
	var newItem models.MenuItem
	if err := c.ShouldBindJSON(&newItem); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}
	_, err := h.DB.Exec(context.Background(),
		"INSERT INTO menu_items (id, name, description, price, category_id, availability_status) VALUES ($1, $2, $3, $4, $5, $6)",
		newItem.ID, newItem.Name, newItem.Description, newItem.Price, newItem.CategoryID, newItem.AvailabilityStatus,
	)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to insert menu item"})
		return
	}
	// Generate embedding in background
	go h.updateEmbedding(newItem.ID, newItem.Name, newItem.Description)
	c.JSON(http.StatusCreated, newItem)
}

// GET /menu.search?query=spicy+chicken&limit=5
// Uses pgvector cosine similarity (<=> operator) for semantic search.
func (h *MenuHandler) SearchMenu(c *gin.Context) {
	query := c.Query("query")
	limitStr := c.DefaultQuery("limit", "5")
	limit, _ := strconv.Atoi(limitStr)
	if limit <= 0 {
		limit = 5
	}

	if query == "" {
		c.JSON(http.StatusBadRequest, gin.H{"error": "query parameter is required"})
		return
	}

	// 1. Generate Embedding via Gemini API
	apiKey := os.Getenv("GOOGLE_API_KEY")
	if apiKey == "" {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "GOOGLE_API_KEY not set in menu service"})
		return
	}

	geminiURL := "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent?key=" + apiKey
	reqBody := fmt.Sprintf(`{"model": "models/gemini-embedding-001", "content": {"parts": [{"text": %q}]}}`, query)

	resp, err := http.Post(geminiURL, "application/json", strings.NewReader(reqBody))
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to contact embedding service"})
		return
	}
	defer resp.Body.Close()

	var geminiResp struct {
		Embedding struct {
			Values []float32 `json:"values"`
		} `json:"embedding"`
	}
	if err := json.NewDecoder(resp.Body).Decode(&geminiResp); err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to parse embedding response"})
		return
	}
	if len(geminiResp.Embedding.Values) == 0 {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "embedding values are empty"})
		return
	}

	// 2. Perform Vector Search using pgvector (<=> operator)
	valStr := make([]string, len(geminiResp.Embedding.Values))
	for i, v := range geminiResp.Embedding.Values {
		valStr[i] = fmt.Sprintf("%f", v)
	}
	vectorStr := "[" + strings.Join(valStr, ",") + "]"

	rows, err := h.DB.Query(context.Background(),
		`SELECT id, name, description, price, availability_status
		 FROM menu_items
		 WHERE availability_status = 'available'
		 ORDER BY embedding <=> $1
		 LIMIT $2`,
		vectorStr, limit,
	)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "search query failed"})
		return
	}
	defer rows.Close()

	var items []models.MenuItem
	for rows.Next() {
		var item models.MenuItem
		if err := rows.Scan(&item.ID, &item.Name, &item.Description, &item.Price, &item.AvailabilityStatus); err != nil {
			continue
		}
		items = append(items, item)
	}
	c.JSON(http.StatusOK, gin.H{"results": items, "count": len(items)})
}

// GET /menu.details?id=1
func (h *MenuHandler) GetMenuDetails(c *gin.Context) {
	id := c.Query("id")
	if id == "" {
		c.JSON(http.StatusBadRequest, gin.H{"error": "id query parameter is required"})
		return
	}
	var item models.MenuItem
	err := h.DB.QueryRow(context.Background(),
		"SELECT id, name, COALESCE(description, ''), price, COALESCE(category_id, ''), availability_status FROM menu_items WHERE id = $1", id,
	).Scan(&item.ID, &item.Name, &item.Description, &item.Price, &item.CategoryID, &item.AvailabilityStatus)
	if err != nil {
		c.JSON(http.StatusNotFound, gin.H{"error": "item not found"})
		return
	}
	c.JSON(http.StatusOK, item)
}

// GET /menu.filter?max_price=15&dietary=dairy-free&category=main-course
func (h *MenuHandler) FilterMenu(c *gin.Context) {
	maxPriceStr := c.Query("max_price")
	dietary := c.Query("dietary")
	category := c.Query("category")

	var maxPrice float64
	if maxPriceStr != "" {
		maxPrice, _ = strconv.ParseFloat(maxPriceStr, 64)
	}

	rows, err := h.DB.Query(context.Background(),
		`SELECT id, name, description, price, availability_status
		 FROM menu_items
		 WHERE availability_status = 'available'
		   AND ($1 = 0 OR price <= $1)
		   AND ($2 = '' OR description ILIKE '%' || $2 || '%')
		   AND ($3 = '' OR category_id = $3)`,
		maxPrice, dietary, category,
	)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "filter failed"})
		return
	}
	defer rows.Close()

	var items []models.MenuItem
	for rows.Next() {
		var item models.MenuItem
		if err := rows.Scan(&item.ID, &item.Name, &item.Description, &item.Price, &item.AvailabilityStatus); err != nil {
			continue
		}
		items = append(items, item)
	}
	c.JSON(http.StatusOK, gin.H{"results": items, "count": len(items)})
}

// PUT /api/v1/menus/:id
func (h *MenuHandler) UpdateMenuItem(c *gin.Context) {
	id := c.Param("id")
	var item models.MenuItem
	if err := c.ShouldBindJSON(&item); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}
	
	// Update regular fields
	_, err := h.DB.Exec(context.Background(),
		"UPDATE menu_items SET name=$1, description=$2, price=$3, category_id=$4, availability_status=$5 WHERE id=$6",
		item.Name, item.Description, item.Price, item.CategoryID, item.AvailabilityStatus, id,
	)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to update menu item"})
		return
	}

	// Update embedding
	go h.updateEmbedding(id, item.Name, item.Description)

	c.JSON(http.StatusOK, item)
}

// DELETE /api/v1/menus/:id
func (h *MenuHandler) DeleteMenuItem(c *gin.Context) {
	id := c.Param("id")
	_, err := h.DB.Exec(context.Background(), "DELETE FROM menu_items WHERE id=$1", id)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to delete menu item"})
		return
	}
	c.JSON(http.StatusOK, gin.H{"message": "deleted"})
}

func (h *MenuHandler) updateEmbedding(id, name, description string) {
	apiKey := os.Getenv("GOOGLE_API_KEY")
	if apiKey == "" {
		fmt.Println("Warning: GOOGLE_API_KEY not set, skipping embedding update")
		return
	}
	text := name + ". " + description
	geminiURL := "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent?key=" + apiKey
	reqBody := fmt.Sprintf(`{"model": "models/gemini-embedding-001", "content": {"parts": [{"text": %q}]}}`, text)

	resp, err := http.Post(geminiURL, "application/json", strings.NewReader(reqBody))
	if err != nil {
		fmt.Printf("failed to contact embedding service: %v\n", err)
		return
	}
	defer resp.Body.Close()

	var geminiResp struct {
		Embedding struct {
			Values []float32 `json:"values"`
		} `json:"embedding"`
	}
	if err := json.NewDecoder(resp.Body).Decode(&geminiResp); err != nil {
		fmt.Printf("failed to parse embedding response: %v\n", err)
		return
	}
	if len(geminiResp.Embedding.Values) == 0 {
		fmt.Println("embedding values are empty")
		return
	}

	valStr := make([]string, len(geminiResp.Embedding.Values))
	for i, v := range geminiResp.Embedding.Values {
		valStr[i] = fmt.Sprintf("%f", v)
	}
	vectorStr := "[" + strings.Join(valStr, ",") + "]"

	_, err = h.DB.Exec(context.Background(),
		"UPDATE menu_items SET embedding = $1 WHERE id = $2", vectorStr, id,
	)
	if err != nil {
		fmt.Printf("failed to save embedding: %v\n", err)
	}
}
