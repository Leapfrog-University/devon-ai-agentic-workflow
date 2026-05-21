package models

type UserProfile struct {
	ID                 string   `json:"id"`
	Name               string   `json:"name"`
	DietaryPreferences []string `json:"dietary_preferences"`
	FavoriteItems      []string `json:"favorite_items"`
}
