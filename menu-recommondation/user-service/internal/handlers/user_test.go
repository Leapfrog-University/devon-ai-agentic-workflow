package handlers

import (
	"context"
	"encoding/json"
	"errors"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"github.com/gin-gonic/gin"
	"github.com/jackc/pgx/v5"
	"github.com/jackc/pgx/v5/pgconn"
	"user-service/internal/db"
	"user-service/internal/models"
)

func TestGetUserProfile(t *testing.T) {
	tests := []struct {
		name           string
		userID         string
		scanFunc       func(...any) error
		expectedStatus int
		expectedBody   *models.UserProfile
		expectError    bool
	}{
		{
			name:   "valid user ID returns 200 OK with user data",
			userID: "user-123",
			scanFunc: func(dest ...any) error {
				if len(dest) >= 3 {
					*dest[0].(*string) = "user-123"
					*dest[1].(*string) = "John Doe"
					*dest[2].(*[]string) = []string{"vegan", "gluten-free"}
				}
				return nil
			},
			expectedStatus: http.StatusOK,
			expectedBody: &models.UserProfile{
				ID:                 "user-123",
				Name:               "John Doe",
				DietaryPreferences: []string{"vegan", "gluten-free"},
			},
			expectError: false,
		},
		{
			name:   "non-existent user returns 404 Not Found",
			userID: "non-existent",
			scanFunc: func(dest ...any) error {
				return pgx.ErrNoRows
			},
			expectedStatus: http.StatusNotFound,
			expectError:    true,
		},
		{
			name:   "database error returns 404",
			userID: "user-456",
			scanFunc: func(dest ...any) error {
				return errors.New("database connection error")
			},
			expectedStatus: http.StatusNotFound,
			expectError:    true,
		},
		{
			name:   "user with no dietary preferences",
			userID: "user-789",
			scanFunc: func(dest ...any) error {
				if len(dest) >= 3 {
					*dest[0].(*string) = "user-789"
					*dest[1].(*string) = "Jane Smith"
					*dest[2].(*[]string) = []string{}
				}
				return nil
			},
			expectedStatus: http.StatusOK,
			expectedBody: &models.UserProfile{
				ID:                 "user-789",
				Name:               "Jane Smith",
				DietaryPreferences: []string{},
			},
			expectError: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			mockQuerier := &db.MockQuerier{
				QueryRowFunc: func(ctx context.Context, sql string, args ...any) pgx.Row {
					return &db.MockRow{ScanFunc: tt.scanFunc}
				},
			}
			handler := NewUserHandler(mockQuerier)

			w := httptest.NewRecorder()
			req := httptest.NewRequest("GET", "/api/v1/users/"+tt.userID, nil)
			c, _ := gin.CreateTestContext(w)
			c.Request = req
			c.Params = []gin.Param{{Key: "id", Value: tt.userID}}

			handler.GetUserProfile(c)

			if w.Code != tt.expectedStatus {
				t.Errorf("expected status %d, got %d", tt.expectedStatus, w.Code)
			}

			if !tt.expectError && tt.expectedBody != nil {
				var response models.UserProfile
				if err := json.Unmarshal(w.Body.Bytes(), &response); err != nil {
					t.Errorf("failed to unmarshal response: %v", err)
				}

				if response.ID != tt.expectedBody.ID {
					t.Errorf("expected user ID %s, got %s", tt.expectedBody.ID, response.ID)
				}
				if response.Name != tt.expectedBody.Name {
					t.Errorf("expected name %s, got %s", tt.expectedBody.Name, response.Name)
				}
				if len(response.DietaryPreferences) != len(tt.expectedBody.DietaryPreferences) {
					t.Errorf("expected %d dietary preferences, got %d",
						len(tt.expectedBody.DietaryPreferences), len(response.DietaryPreferences))
				}
			}
		})
	}
}

func TestCreateUserProfile(t *testing.T) {
	tests := []struct {
		name           string
		payload        string
		execFunc       func(context.Context, string, ...any) (pgconn.CommandTag, error)
		expectedStatus int
		expectError    bool
	}{
		{
			name:    "valid payload returns 201 Created",
			payload: `{"id":"user-new","name":"Alice","dietary_preferences":["vegetarian"]}`,
			execFunc: func(ctx context.Context, sql string, args ...any) (pgconn.CommandTag, error) {
				return pgconn.CommandTag{}, nil
			},
			expectedStatus: http.StatusCreated,
			expectError:    false,
		},
		{
			name:    "upsert returns 201 Created",
			payload: `{"id":"user-existing","name":"Updated Name","dietary_preferences":["vegan"]}`,
			execFunc: func(ctx context.Context, sql string, args ...any) (pgconn.CommandTag, error) {
				return pgconn.CommandTag{}, nil
			},
			expectedStatus: http.StatusCreated,
			expectError:    false,
		},
		{
			name:           "malformed JSON returns 400 Bad Request",
			payload:        `{"id":"user-bad"`,
			expectedStatus: http.StatusBadRequest,
			expectError:    true,
		},
		{
			name:    "database error returns 500",
			payload: `{"id":"user-error","name":"Bob","dietary_preferences":[]}`,
			execFunc: func(ctx context.Context, sql string, args ...any) (pgconn.CommandTag, error) {
				return pgconn.CommandTag{}, errors.New("database error")
			},
			expectedStatus: http.StatusInternalServerError,
			expectError:    true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			mockQuerier := &db.MockQuerier{
				ExecFunc: tt.execFunc,
			}
			handler := NewUserHandler(mockQuerier)

			w := httptest.NewRecorder()
			req := httptest.NewRequest("POST", "/api/v1/users", strings.NewReader(tt.payload))
			req.Header.Set("Content-Type", "application/json")
			c, _ := gin.CreateTestContext(w)
			c.Request = req

			handler.CreateUserProfile(c)

			if w.Code != tt.expectedStatus {
				t.Errorf("expected status %d, got %d", tt.expectedStatus, w.Code)
			}

			if !tt.expectError && tt.expectedStatus == http.StatusCreated {
				var response models.UserProfile
				if err := json.Unmarshal(w.Body.Bytes(), &response); err != nil {
					t.Errorf("failed to unmarshal response: %v", err)
				}
				if response.ID == "" {
					t.Errorf("expected user ID in response, got empty")
				}
			}
		})
	}
}

func TestGetAllUsers(t *testing.T) {
	tests := []struct {
		name           string
		queryFunc      func(context.Context, string, ...any) (pgx.Rows, error)
		expectedStatus int
		expectedCount  int
		expectError    bool
	}{
		{
			name: "returns list of users with 200 OK",
			queryFunc: func(ctx context.Context, sql string, args ...any) (pgx.Rows, error) {
				users := []models.UserProfile{
					{ID: "user-1", Name: "Alice", DietaryPreferences: []string{"vegan"}},
					{ID: "user-2", Name: "Bob", DietaryPreferences: []string{"gluten-free"}},
				}
				return &db.MockRows{
					NextFunc: func() bool {
						return len(users) > 0
					},
					ScanFunc: func(dest ...any) error {
						if len(users) > 0 {
							user := users[0]
							users = users[1:]
							if len(dest) >= 3 {
								*dest[0].(*string) = user.ID
								*dest[1].(*string) = user.Name
								*dest[2].(*[]string) = user.DietaryPreferences
							}
						}
						return nil
					},
				}, nil
			},
			expectedStatus: http.StatusOK,
			expectedCount:  2,
			expectError:    false,
		},
		{
			name: "returns empty list with 200 OK",
			queryFunc: func(ctx context.Context, sql string, args ...any) (pgx.Rows, error) {
				return &db.MockRows{
					NextFunc: func() bool {
						return false
					},
				}, nil
			},
			expectedStatus: http.StatusOK,
			expectedCount:  0,
			expectError:    false,
		},
		{
			name: "database error returns 500",
			queryFunc: func(ctx context.Context, sql string, args ...any) (pgx.Rows, error) {
				return nil, errors.New("database error")
			},
			expectedStatus: http.StatusInternalServerError,
			expectError:    true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			mockQuerier := &db.MockQuerier{
				QueryFunc: tt.queryFunc,
			}
			handler := NewUserHandler(mockQuerier)

			w := httptest.NewRecorder()
			req := httptest.NewRequest("GET", "/api/v1/users", nil)
			c, _ := gin.CreateTestContext(w)
			c.Request = req

			handler.GetAllUsers(c)

			if w.Code != tt.expectedStatus {
				t.Errorf("expected status %d, got %d", tt.expectedStatus, w.Code)
			}

			if !tt.expectError && tt.expectedStatus == http.StatusOK {
				var response []models.UserProfile
				if err := json.Unmarshal(w.Body.Bytes(), &response); err != nil {
					t.Errorf("failed to unmarshal response: %v", err)
				}
				if len(response) != tt.expectedCount {
					t.Errorf("expected %d users, got %d", tt.expectedCount, len(response))
				}
			}
		})
	}
}

func TestDeleteUserProfile(t *testing.T) {
	tests := []struct {
		name           string
		userID         string
		execFunc       func(context.Context, string, ...any) (pgconn.CommandTag, error)
		expectedStatus int
		expectError    bool
	}{
		{
			name:   "successful deletion returns 200 OK",
			userID: "user-delete",
			execFunc: func(ctx context.Context, sql string, args ...any) (pgconn.CommandTag, error) {
				return pgconn.CommandTag{}, nil
			},
			expectedStatus: http.StatusOK,
			expectError:    false,
		},
		{
			name:   "database error returns 500",
			userID: "user-error",
			execFunc: func(ctx context.Context, sql string, args ...any) (pgconn.CommandTag, error) {
				return pgconn.CommandTag{}, errors.New("database error")
			},
			expectedStatus: http.StatusInternalServerError,
			expectError:    true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			mockQuerier := &db.MockQuerier{
				ExecFunc: tt.execFunc,
			}
			handler := NewUserHandler(mockQuerier)

			w := httptest.NewRecorder()
			req := httptest.NewRequest("DELETE", "/api/v1/users/"+tt.userID, nil)
			c, _ := gin.CreateTestContext(w)
			c.Request = req
			c.Params = []gin.Param{{Key: "id", Value: tt.userID}}

			handler.DeleteUserProfile(c)

			if w.Code != tt.expectedStatus {
				t.Errorf("expected status %d, got %d", tt.expectedStatus, w.Code)
			}
		})
	}
}
