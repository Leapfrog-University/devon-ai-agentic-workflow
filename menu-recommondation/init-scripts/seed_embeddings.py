import os
import requests
import json
import psycopg

# Default to the docker-compose DB settings
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")
DB_NAME = os.getenv("DB_NAME", "menudb")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

def generate_embedding(text: str) -> list[float]:
    if not GOOGLE_API_KEY:
        print("Warning: GOOGLE_API_KEY not set. Using random placeholder embedding.")
        # Optional: return a random vector of len 768 if key is missing
        return [0.0] * 3072
        
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent?key={GOOGLE_API_KEY}"
    payload = {
        "model": "models/gemini-embedding-001",
        "content": {
            "parts": [{"text": text}]
        }
    }
    resp = requests.post(url, json=payload)
    resp.raise_for_status()
    data = resp.json()
    return data["embedding"]["values"]

def main():
    print(f"Connecting to Postgres at {DB_HOST}:{DB_PORT}...")
    try:
        conn = psycopg.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT,
            autocommit=True
        )
    except Exception as e:
        print(f"Failed to connect to database: {e}")
        return

    cur = conn.cursor()
    
    # 1. Update schema if needed (for safe local dev when table already exists)
    try:
        cur.execute("ALTER TABLE menu_items ALTER COLUMN embedding TYPE vector(3072);")
        print("Updated embedding column to vector(3072)")
    except Exception as e:
        # Might fail if not installed or exists, but we can proceed
        pass
        
    cur.execute("SELECT id, name, description FROM menu_items WHERE embedding IS NULL")
    items = cur.fetchall()
    
    if not items:
        print("No items found without embeddings. Seeding complete.")
        return
        
    print(f"Found {len(items)} items needing embeddings. Generating...")
    for item_id, name, desc in items:
        text_to_embed = f"{name}. {desc}"
        print(f"Embedding {item_id}: {name}")
        emb = generate_embedding(text_to_embed)
        
        # Postgres vector type can be parsed from a Python list dynamically using [1.2, 3.4...] string
        vec_str = "[" + ",".join(str(f) for f in emb) + "]"
        cur.execute("UPDATE menu_items SET embedding = %s WHERE id = %s", (vec_str, item_id))
        
    print("Seeding complete!")
    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
