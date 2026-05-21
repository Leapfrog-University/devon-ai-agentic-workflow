package models

type MenuItem struct {
	ID                 string   `json:"id"`
	Name               string   `json:"name"`
	Description        string   `json:"description"`
	Price              float64  `json:"price"`
	CategoryID         string   `json:"category_id"`
	AvailabilityStatus string   `json:"availability_status"`
	Ingredients        []string `json:"ingredients"`
}
