
-- ==========================================
-- GOALLENS - CLUB BRANDING PALETTES
-- Initial experimental colour palettes
-- ==========================================

INSERT INTO club_branding (
    club_id,
    badge_path,
    primary_colour,
    secondary_colour,
    accent_colour
)
VALUES
    (1044, '09_Assets/club_badges/premier_league/afc_bournemouth.png', '#C31116', '#FFFFFF', NULL),
    (57,   '09_Assets/club_badges/premier_league/arsenal.png', '#EF0107', '#9C824A', NULL),
    (58,   '09_Assets/club_badges/premier_league/aston_villa.png', '#94BEE5', '#480024', NULL),
    (402,  '09_Assets/club_badges/premier_league/brentford.png', '#E30613', '#FFFFFF', NULL),
    (397,  '09_Assets/club_badges/premier_league/brighton.png', '#005DAA', '#FFFFFF', NULL),
    (61,   '09_Assets/club_badges/premier_league/chelsea.png', '#051495', '#FFFFFF', NULL),
    (1076, '09_Assets/club_badges/premier_league/coventry_city.png', '#059DD9', '#DFE5E9', NULL),
    (354,  '09_Assets/club_badges/premier_league/crystal_palace.png', '#1B458F', '#FFFFFF', NULL),
    (62,   '09_Assets/club_badges/premier_league/everton.png', '#274488', '#FFFFFF', NULL),
    (63,   '09_Assets/club_badges/premier_league/fulham.png', '#CC0000', '#454545', NULL),
    (322,  '09_Assets/club_badges/premier_league/hull_city.png', '#F08A01', '#0F1820', NULL),
    (349,  '09_Assets/club_badges/premier_league/ipswich_town.png', '#3A64A3', '#DE2C37', NULL),
    (341,  '09_Assets/club_badges/premier_league/leeds_united.png', '#FFDF10', '#0057A4', NULL),
    (64,   '09_Assets/club_badges/premier_league/liverpool.png', '#E51C25', '#FFFFFF', NULL),
    (65,   '09_Assets/club_badges/premier_league/manchester_city.png', '#6CADDF', '#00285E', NULL),
    (66,   '09_Assets/club_badges/premier_league/manchester_united.png', '#DA020E', '#FFE500', NULL),
    (67,   '09_Assets/club_badges/premier_league/newcastle_united.png', '#231F20', '#00B6F1', NULL),
    (351,  '09_Assets/club_badges/premier_league/nottingham_forest.png', '#F00000', '#FFFFFF', NULL),
    (71,   '09_Assets/club_badges/premier_league/sunderland.png', '#EB172B', '#211E1E', NULL),
    (73,   '09_Assets/club_badges/premier_league/tottenham.png', '#000A3C', '#FFFFFF', NULL)

ON CONFLICT (club_id)
DO UPDATE SET
    badge_path = EXCLUDED.badge_path,
    primary_colour = EXCLUDED.primary_colour,
    secondary_colour = EXCLUDED.secondary_colour,
    accent_colour = EXCLUDED.accent_colour;
