-- Create the pgvector extension for semantic search
CREATE EXTENSION IF NOT EXISTS vector;

-- Create the Menu Items table
CREATE TABLE IF NOT EXISTS menu_items (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2),
    category_id VARCHAR(50),
    availability_status VARCHAR(50),
    -- storing the embedding (e.g., Gemini models typically use 768 dimensions)
    embedding vector(3072) 
);

-- Create the User Profiles table
CREATE TABLE IF NOT EXISTS user_profiles (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    -- Store dietary preferences as an array of strings for easy querying
    dietary_preferences TEXT[]
);

-- Insert dummy User data for scaffolding testing
INSERT INTO user_profiles (id, name, dietary_preferences) 
VALUES ('user123', 'Test User', ARRAY['dairy-free', 'high-protein'])
ON CONFLICT DO NOTHING;

-- Insert dummy Menu data
INSERT INTO menu_items (id, name, description, price, availability_status)
VALUES 
('1', 'Spicy Basil Chicken', 'Delicious spicy chicken with fresh basil. (High Protein, Dairy-Free)', 12.99, 'available'),
('2', 'Vegan Buddha Bowl', 'Quinoa, roasted chickpeas, avocado, and tahini dressing. (Vegan, High Protein)', 14.50, 'available'),
('3', 'Creamy Alfredo Pasta', 'Rich parmesan cream sauce over fettuccine. (Contains Dairy)', 16.00, 'available'),
('4', 'Grilled Salmon', 'Freshly grilled wild-caught salmon with lemon butter sauce. (Seafood, High Protein, Gluten-Free)', 22.50, 'available')
ON CONFLICT DO NOTHING;
