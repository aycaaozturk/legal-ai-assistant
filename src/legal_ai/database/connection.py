import os
import psycopg
from pgvector.psycopg import register_vector

from dotenv import load_dotenv

load_dotenv()

def get_connection():

    # Read database credentials from environment variables.
    connection = psycopg.connect(
        dbname=os.getenv("DB_NAME", "legal_ai"),
        user=os.getenv("DB_USER", "legal_ai_user"),
        password=os.environ["DB_PASSWORD"],
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432"))
    )

    # Register pgvector support for PostgreSQL.
    register_vector(connection)

    return connection


# postgres: admin user with full permissions
# legal_ai_user: application user with limited permissions