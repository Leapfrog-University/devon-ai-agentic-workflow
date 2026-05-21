package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"

	"github.com/gin-contrib/cors"
	"github.com/gin-gonic/gin"
)

type SearchRequest struct {
	Query string `json:"query"`
}

type TavilySearchRequest struct {
	APIKey      string `json:"api_key"`
	Query       string `json:"query"`
	SearchDepth string `json:"search_depth"`
	MaxResults  int    `json:"max_results"`
}

type TavilyResult struct {
	Title   string `json:"title"`
	URL     string `json:"url"`
	Content string `json:"content"`
	Score   float64 `json:"score"`
}

type TavilyResponse struct {
	Results []TavilyResult `json:"results"`
}

func main() {
	router := gin.Default()

	// Enable CORS for frontend and other microservices
	router.Use(cors.New(cors.Config{
		AllowOrigins:     []string{"*"},
		AllowMethods:     []string{"GET", "POST", "PUT", "DELETE", "OPTIONS"},
		AllowHeaders:     []string{"Origin", "Content-Type", "Accept", "Authorization"},
		ExposeHeaders:    []string{"Content-Length"},
		AllowCredentials: true,
	}))

	router.GET("/search", handleSearch)
	router.GET("/health", func(c *gin.Context) {
		c.JSON(200, gin.H{"status": "UP"})
	})

	log.Println("Web Search Service is starting on port 8083...")
	if err := router.Run(":8083"); err != nil {
		log.Fatal("Failed to run server: ", err)
	}
}

func handleSearch(c *gin.Context) {
	query := c.Query("q")
	if query == "" {
		c.JSON(http.StatusBadRequest, gin.H{"error": "query parameter 'q' is required"})
		return
	}

	apiKey := os.Getenv("TAVILY_API_KEY")
	if apiKey == "" {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "TAVILY_API_KEY is not set"})
		return
	}

	// Call Tavily Search API
	tavilyReq := TavilySearchRequest{
		APIKey:      apiKey,
		Query:       query,
		SearchDepth: "basic",
		MaxResults:  3,
	}

	jsonData, err := json.Marshal(tavilyReq)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to encode request"})
		return
	}

	resp, err := http.Post("https://api.tavily.com/search", "application/json", bytes.NewBuffer(jsonData))
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to call Tavily API"})
		return
	}
	defer resp.Body.Close()

	if resp.StatusCode != http.StatusOK {
		c.JSON(resp.StatusCode, gin.H{"error": fmt.Sprintf("Tavily API returned status %d", resp.StatusCode)})
		return
	}

	var tavilyResp TavilyResponse
	if err := json.NewDecoder(resp.Body).Decode(&tavilyResp); err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "failed to decode Tavily response"})
		return
	}

	// Format results for the LLM
	var output string
	for i, res := range tavilyResp.Results {
		output += fmt.Sprintf("[%d] %s: %s (Source: %s)\n", i+1, res.Title, res.Content, res.URL)
	}

	if output == "" {
		output = "No search results found for the given query."
	}

	c.String(http.StatusOK, output)
}
