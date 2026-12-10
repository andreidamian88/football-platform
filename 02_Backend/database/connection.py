
import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


# Locate the GoalLens project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load database credentials
load_dotenv(PROJECT_ROOT / ".env")


def get_database_connection():

    try:
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port="5432"
        )

        return connection

    except psycopg2.Error as error:

        print(f"Database connection failed: {error}")

        return None
