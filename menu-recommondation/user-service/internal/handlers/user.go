package handlers

import (
	"context"
	"net/http"

	"user-service/internal/db"
	"user-service/internal/models"

	"github.com/gin-gonic/gin"
)

type UserHandler struct {
	Querier db.Querier
}

func NewUserHandler(querier db.Querier) *UserHandler {
	return &UserHandler{Querier: querier}
}

// GET /api/v1/users/:id
func (h *UserHandler) GetUserProfile(c *gin.Context) {
	userID := c.Param("id")
	var profile models.UserProfile
	err := h.Querier.QueryRow(context.Background(),
		"SELECT id, name, dietary_preferences FROM user_profiles WHERE id = $1", userID,
	).Scan(&profile.ID, &profile.Name, &profile.DietaryPreferences)
	if err != nil {
		c.JSON(http.StatusNotFound, gin.H{"error": "user not found"})
		return
	}
	c.JSON(http.StatusOK, profile)
}

// POST /api/v1/users — create or upsert a user profile
func (h *UserHandler) CreateUserProfile(c *gin.Context) {
	var profile models.UserProfile
	if err := c.ShouldBindJSON(&profile); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}
	_, err := h.Querier.Exec(context.Background(),
		`INSERT INTO user_profiles (id, name, dietary_preferences)
		 VALUES ($1, $2, $3)
		 ON CONFLICT (id) DO UPDATE SET name = $2, dietary_preferences = $3`,
		profile.ID, profile.Name, profile.DietaryPreferences,
	)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to save user profile"})
		return
	}
	c.JSON(http.StatusCreated, profile)
}

// GET /api/v1/users
func (h *UserHandler) GetAllUsers(c *gin.Context) {
	rows, err := h.Querier.Query(context.Background(), "SELECT id, name, dietary_preferences FROM user_profiles")
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to expected users"})
		return
	}
	defer rows.Close()

	var profiles []models.UserProfile
	for rows.Next() {
		var profile models.UserProfile
		if err := rows.Scan(&profile.ID, &profile.Name, &profile.DietaryPreferences); err == nil {
			profiles = append(profiles, profile)
		}
	}
	c.JSON(http.StatusOK, profiles)
}

// DELETE /api/v1/users/:id
func (h *UserHandler) DeleteUserProfile(c *gin.Context) {
	id := c.Param("id")
	_, err := h.Querier.Exec(context.Background(), "DELETE FROM user_profiles WHERE id=$1", id)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to delete user profile"})
		return
	}
	c.JSON(http.StatusOK, gin.H{"message": "deleted"})
}
