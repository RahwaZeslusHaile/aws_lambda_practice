import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    db_url = os.getenv("DATABASE_URL")
    print(f"DEBUG: DATABASE_URL is set? {bool(db_url)}")

    if not db_url:
        raise ValueError("DATABASE_URL is missing from the environment!")

    try:
        return psycopg.connect(db_url)
    except psycopg.Error as e:
        print(f"Database connection failed: {e}")
        raise

with get_connection() as session:
    with session.cursor() as cursor:
        cursor.execute("SELECT version()")
        print("Connected! DB Version:", cursor.fetchone())

