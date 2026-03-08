import os
import psycopg2
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def init_db():
    if not DATABASE_URL:
        print("Error: DATABASE_URL not found in environment.")
        return

    try:
        # Connect to your postgres DB
        conn = psycopg2.connect(DATABASE_URL)
        # Open a cursor to perform database operations
        cur = conn.cursor()
        
        # Read the schema file
        with open('schema.sql', 'r') as f:
            schema_sql = f.read()

        print("Executing schema.sql...")
        cur.execute(schema_sql)
        
        # Commit changes
        conn.commit()
        print("Database initialized successfully!")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if 'conn' in locals() and conn:
            cur.close()
            conn.close()

if __name__ == '__main__':
    init_db()
