
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote
from io import BytesIO
from PIL import Image
from dotenv import load_dotenv
import psycopg2
import os


# ==========================================
# GOALLENS - CLUB BADGE DOWNLOADER
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

BADGE_FOLDER = (
    PROJECT_ROOT
    / "09_Assets"
    / "club_badges"
    / "premier_league"
)

SOURCE_URL = (
    "https://raw.githubusercontent.com/"
    "luukhopman/football-logos/master/"
    "logos/England%20-%20Premier%20League/"
)

load_dotenv(PROJECT_ROOT / ".env")


# Database name: (source filename, destination filename)

CLUB_FILES = {
    "AFC Bournemouth": ("AFC Bournemouth.png", "afc_bournemouth.png"),
    "Arsenal FC": ("Arsenal FC.png", "arsenal.png"),
    "Aston Villa FC": ("Aston Villa.png", "aston_villa.png"),
    "Brentford FC": ("Brentford FC.png", "brentford.png"),
    "Brighton & Hove Albion FC": ("Brighton & Hove Albion.png", "brighton.png"),
    "Chelsea FC": ("Chelsea FC.png", "chelsea.png"),
    "Coventry City FC": ("Coventry City.png", "coventry_city.png"),
    "Crystal Palace FC": ("Crystal Palace.png", "crystal_palace.png"),
    "Everton FC": ("Everton FC.png", "everton.png"),
    "Fulham FC": ("Fulham FC.png", "fulham.png"),
    "Hull City AFC": ("Hull City.png", "hull_city.png"),
    "Ipswich Town FC": ("Ipswich Town.png", "ipswich_town.png"),
    "Leeds United FC": ("Leeds United.png", "leeds_united.png"),
    "Liverpool FC": ("Liverpool FC.png", "liverpool.png"),
    "Manchester City FC": ("Manchester City.png", "manchester_city.png"),
    "Manchester United FC": ("Manchester United.png", "manchester_united.png"),
    "Newcastle United FC": ("Newcastle United.png", "newcastle_united.png"),
    "Nottingham Forest FC": ("Nottingham Forest.png", "nottingham_forest.png"),
    "Sunderland AFC": ("Sunderland AFC.png", "sunderland.png"),
    "Tottenham Hotspur FC": ("Tottenham Hotspur.png", "tottenham.png"),
}


def get_database_clubs():

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port="5432"
    )

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT club_name
            FROM clubs
            ORDER BY club_name;
        """)

        return [row[0] for row in cursor.fetchall()]

    finally:
        connection.close()


def download_badge(club_name):

    source_filename, destination_filename = CLUB_FILES[club_name]

    output_path = BADGE_FOLDER / destination_filename

    if output_path.exists():
        print(f"SKIPPED: {club_name} - badge already exists")
        return "skipped"

    url = SOURCE_URL + quote(source_filename, safe="")

    request = Request(
        url,
        headers={"User-Agent": "GoalLens/1.0"}
    )

    try:
        with urlopen(request, timeout=30) as response:
            image_data = response.read()

        with Image.open(BytesIO(image_data)) as image:
            if image.format != "PNG":
                raise ValueError("Source file is not a PNG")

            image.verify()

        output_path.write_bytes(image_data)

        print(f"SUCCESS: {club_name}")
        return "success"

    except Exception as error:

        print(f"FAILED: {club_name} - {error}")
        return "failed"


def main():

    BADGE_FOLDER.mkdir(parents=True, exist_ok=True)

    clubs = get_database_clubs()

    results = {
        "success": 0,
        "skipped": 0,
        "failed": 0
    }

    print("\nGOALLENS CLUB BADGE DOWNLOADER")
    print("=" * 45)

    for club in clubs:

        if club not in CLUB_FILES:
            print(f"NO MAPPING: {club}")
            results["failed"] += 1
            continue

        result = download_badge(club)
        results[result] += 1

    print("\nDOWNLOAD SUMMARY")
    print("=" * 45)

    for result, count in results.items():
        print(f"{result.upper()}: {count}")

    print(f"TOTAL DATABASE CLUBS: {len(clubs)}")


if __name__ == "__main__":
    main()
