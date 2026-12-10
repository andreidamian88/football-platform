
from pathlib import Path
from collections import Counter
from PIL import Image


# ==========================================
# GOALLENS - CLUB COLOUR ANALYSER
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

BADGE_FOLDER = (
    PROJECT_ROOT
    / "09_Assets"
    / "club_badges"
    / "premier_league"
)


def analyse_badge(image_path):

    image = Image.open(image_path).convert("RGBA")

    # Resize to make colour analysis faster
    image.thumbnail((200, 200))

    pixels = []

    for red, green, blue, alpha in image.getdata():

        # Ignore transparent pixels
        if alpha < 200:
            continue

        # Ignore nearly white and nearly black pixels
        if red > 245 and green > 245 and blue > 245:
            continue

        if red < 15 and green < 15 and blue < 15:
            continue

        pixels.append((red, green, blue))

    colours = Counter(pixels)

    return colours.most_common(5)


def rgb_to_hex(rgb):

    return "#{:02X}{:02X}{:02X}".format(*rgb)


def main():

    print("\nGOALLENS - CLUB COLOUR ANALYSIS")
    print("=" * 55)

    for image_path in sorted(BADGE_FOLDER.glob("*.png")):

        colours = analyse_badge(image_path)

        print(f"\n{image_path.stem}")

        for rgb, frequency in colours[:3]:

            print(
                f"  {rgb_to_hex(rgb)} "
                f"({frequency} pixels)"
            )

    print("\nAnalysis complete.")


if __name__ == "__main__":
    main()
