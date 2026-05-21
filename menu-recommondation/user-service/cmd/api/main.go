package main

import (
	"context"
	"log"

	"user-service/internal/db"
	"user-service/internal/handlers"

	"github.com/gin-gonic/gin"
	"github.com/gin-contrib/cors"
)

func main() {
	pool, err := db.Connect(context.Background())
	if err != nil {
		log.Fatalf("Could not connect to database: %v", err)
	}
	defer pool.Close()

	userHandler := handlers.NewUserHandler(pool)

	router := gin.Default()

	// Enable CORS for frontend application
	router.Use(cors.New(cors.Config{
		AllowOrigins:     []string{"*"},
		AllowMethods:     []string{"GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"},
		AllowHeaders:     []string{"Origin", "Content-Type", "Accept", "Authorization"},
		ExposeHeaders:    []string{"Content-Length"},
		AllowCredentials: true,
	}))

	// ─── REST Endpoints ────────────────────────────────────────────────────────
	router.GET("/api/v1/users", userHandler.GetAllUsers)
	router.GET("/api/v1/users/:id", userHandler.GetUserProfile)
	router.POST("/api/v1/users", userHandler.CreateUserProfile)
	router.DELETE("/api/v1/users/:id", userHandler.DeleteUserProfile)

	// ─── Health Check (includes DB ping) ──────────────────────────────────────
	router.GET("/health", func(c *gin.Context) {
		if err := pool.Ping(context.Background()); err != nil {
			c.JSON(503, gin.H{"status": "DOWN", "reason": "db unreachable"})
			return
		}
		c.JSON(200, gin.H{"status": "UP"})
	})

	log.Println("User Service is starting on port 8082...")
	if err := router.Run(":8082"); err != nil {
		log.Fatal("Failed to run server: ", err)
	}
}
