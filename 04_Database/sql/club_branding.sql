
-- ==========================================
-- GOALLENS: CLUB BRANDING
-- ==========================================

-- Create club branding table
CREATE TABLE IF NOT EXISTS club_branding (
    club_id INTEGER PRIMARY KEY,
    badge_path VARCHAR(255) NOT NULL,
    primary_colour VARCHAR(7) NOT NULL,
    secondary_colour VARCHAR(7),
    accent_colour VARCHAR(7),

    CONSTRAINT fk_club_branding_club
        FOREIGN KEY (club_id)
        REFERENCES clubs(club_id)
        ON DELETE CASCADE
);

-- Manchester City branding
INSERT INTO club_branding (
    club_id,
    badge_path,
    primary_colour,
    secondary_colour,
    accent_colour
)
VALUES (
    65,
    '09_Assets/club_badges/premier_league/manchester_city.png',
    '#6CABDD',
    '#FFFFFF',
    '#1C2C5B'
)
ON CONFLICT (club_id) DO NOTHING;

-- Liverpool branding
INSERT INTO club_branding (
    club_id,
    badge_path,
    primary_colour,
    secondary_colour,
    accent_colour
)
VALUES (
    64,
    '09_Assets/club_badges/premier_league/liverpool.png',
    '#C8102E',
    '#FFFFFF',
    '#00B2A9'
)
ON CONFLICT (club_id) DO NOTHING;
