package main

import (
	"context"
	"log"

	"menu-service/internal/db"
	"menu-service/internal/handlers"

	"github.com/gin-gonic/gin"
	"github.com/gin-contrib/cors"
)

func main() {
	// Connect to PostgreSQL on startup — fail fast if database is unreachable
	pool, err := db.Connect(context.Background())
	if err != nil {
		log.Fatalf("Could not connect to database: %v", err)
	}
	defer pool.Close()

	// Inject the pool into the handler struct (Dependency Injection)
	menuHandler := handlers.NewMenuHandler(pool)

	router := gin.Default()

	// Enable CORS for frontend application
	router.Use(cors.New(cors.Config{
		AllowOrigins:     []string{"*"},
		AllowMethods:     []string{"GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"},
		AllowHeaders:     []string{"Origin", "Content-Type", "Accept", "Authorization"},
		ExposeHeaders:    []string{"Content-Length"},
		AllowCredentials: true,
	}))

	// ─── Standard CRUD REST Endpoints ─────────────────────────────────────────
	router.GET("/api/v1/menus", menuHandler.GetMenuItems)
	router.POST("/api/v1/menus", menuHandler.CreateMenuItem)
	router.PUT("/api/v1/menus/:id", menuHandler.UpdateMenuItem)
	router.DELETE("/api/v1/menus/:id", menuHandler.DeleteMenuItem)

	// ─── MCP Tool Endpoints (called by the Python LangChain Agent) ────────────
	router.GET("/menu.search", menuHandler.SearchMenu)
	router.GET("/menu.details", menuHandler.GetMenuDetails)
	router.GET("/menu.filter", menuHandler.FilterMenu)

	// ─── Health Check ──────────────────────────────────────────────────────────
	router.GET("/health", func(c *gin.Context) {
		if err := pool.Ping(context.Background()); err != nil {
			c.JSON(503, gin.H{"status": "DOWN", "reason": "db unreachable"})
			return
		}
		c.JSON(200, gin.H{"status": "UP"})
	})

	log.Println("Menu Service (MCP Server) is starting on port 8081...")
	if err := router.Run(":8081"); err != nil {
		log.Fatal("Failed to run server: ", err)
	}
}
