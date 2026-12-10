
from pathlib import Path

from database.connection import get_database_connection


# ==========================================
# GOALLENS - CLUB BRANDING SERVICE
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def get_club_branding(club_name):
    """
    Retrieve a club's badge and colour information
    from the GoalLens PostgreSQL database.
    """

    connection = get_database_connection()

    if connection is None:
        return None

    try:
        with connection.cursor() as cursor:

            cursor.execute("""
                SELECT
                    c.club_id,
                    c.club_name,
                    cb.badge_path,
                    cb.primary_colour,
                    cb.secondary_colour,
                    cb.accent_colour
                FROM clubs c
                LEFT JOIN club_branding cb
                    ON c.club_id = cb.club_id
                WHERE c.club_name = %s;
            """, (club_name,))

            result = cursor.fetchone()

        if result is None:
            return None

        return {
            "club_id": result[0],
            "club_name": result[1],
            "badge_path": (
                PROJECT_ROOT / result[2]
                if result[2] else None
            ),
            "primary_colour": result[3],
            "secondary_colour": result[4],
            "accent_colour": result[5]
        }

    finally:
        connection.close()
