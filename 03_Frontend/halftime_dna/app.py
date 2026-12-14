
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os
import psycopg2
from dotenv import load_dotenv
from pathlib import Path
import base64 

# ==========================================
# GOALLENS BACKEND
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

import sys
sys.path.insert(0, str(PROJECT_ROOT / "02_Backend"))

from branding.club_branding import get_club_branding
# ==========================================
# GOALLENS - HALF-TIME DNA
# ==========================================

st.set_page_config(
    page_title="GoalLens | Half-Time DNA",
    page_icon="⚽",
    layout="wide"
)
# Database configuration
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
load_dotenv(PROJECT_ROOT / ".env")
import sys
sys.path.insert(0, str(PROJECT_ROOT / "02_Backend"))
from branding.club_branding import get_club_branding
# ==========================================

# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_database_connection():

    try:
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        return connection

    except psycopg2.Error as error:
        st.error("Could not connect to the GoalLens database.")
        st.error(str(error))

        return None


# ==========================================
# GOALLENS V2 - DYNAMIC FILTERS
# ==========================================

def get_available_countries(connection):
    """Return countries with available match data."""

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT DISTINCT c.country
            FROM competitions c
            JOIN matches m
                ON m.competition_id = c.competition_id
            ORDER BY c.country;
        """)
        return [row[0] for row in cursor.fetchall()]


def get_competitions_by_country(connection, country):
    """Return competitions with match data for a country."""

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT DISTINCT
                c.competition_id,
                c.competition_name
            FROM competitions c
            JOIN matches m
                ON m.competition_id = c.competition_id
            WHERE c.country = %s
            ORDER BY c.competition_name;
        """, (country,))

        return cursor.fetchall()


def get_seasons_by_competition(connection, competition_id):
    """Return available seasons for a competition."""

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT DISTINCT season
            FROM matches
            WHERE competition_id = %s
            ORDER BY season DESC;
        """, (competition_id,))

        return [row[0] for row in cursor.fetchall()]


def get_clubs_by_competition(connection, competition_id):
    """Return clubs registered in a competition."""

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT DISTINCT
                c.club_id,
                c.club_name
            FROM club_competitions cc
            JOIN clubs c
                ON c.club_id = cc.club_id
            WHERE cc.competition_id = %s
            ORDER BY c.club_name;
        """, (competition_id,))

        return cursor.fetchall()


# ==========================================
# GOALLENS V2 - RETRIEVE ANALYSIS DATA
# ==========================================

def get_competition_overview_v2(connection, competition_id, season):
    """Retrieve overview statistics for a selected competition and season."""

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    competition_id,
                    competition,
                    season,
                    total_fixtures,
                    completed_matches,
                    home_leads,
                    away_leads,
                    level_at_halftime,
                    home_leads_protected,
                    away_leads_protected,
                    home_lead_protection_pct,
                    away_lead_protection_pct,
                    home_points_dropped,
                    away_points_dropped,
                    home_comeback_wins,
                    away_comeback_wins
                FROM vw_halftime_dna_overview_v2
                WHERE competition_id = %s
                  AND season = %s;
            """, (competition_id, season))

            result = cursor.fetchone()

            if result is None:
                return None

            columns = [description[0] for description in cursor.description]

            return dict(zip(columns, result))

    except psycopg2.Error as error:
        st.error("Could not retrieve V2 competition overview.")
        st.error(str(error))
        return None


def get_club_behaviour_v2(connection, competition_id, season):
    """Retrieve club behaviour for a selected competition and season."""

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    competition_id,
                    competition,
                    season,
                    club_id,
                    club_name,
                    venue,
                    completed_matches,
                    halftime_leads,
                    leads_protected,
                    leads_drawn,
                    leads_lost,
                    points_dropped,
                    comeback_opportunities,
                    comeback_wins,
                    avoided_defeats,
                    lead_protection_pct,
                    comeback_win_pct,
                    avoided_defeat_pct
                FROM vw_halftime_dna_team_behaviour_v2
                WHERE competition_id = %s
                  AND season = %s
                ORDER BY club_name, venue;
            """, (competition_id, season))

            results = cursor.fetchall()

            columns = [description[0] for description in cursor.description]

            return [
                dict(zip(columns, row))
                for row in results
            ]

    except psycopg2.Error as error:
        st.error("Could not retrieve V2 club behaviour.")
        st.error(str(error))
        return []
    


# ==========================================
# RETRIEVE CLUB BEHAVIOUR
# ==========================================

def get_club_behaviour(connection):

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                club_name,
                venue,
                completed_matches,
                halftime_leads,
                leads_protected,
                leads_drawn,
                leads_lost,
                points_dropped,
                comeback_opportunities,
                comeback_wins,
                avoided_defeats,
                lead_protection_pct,
                comeback_win_pct,
                avoided_defeat_pct
            FROM vw_halftime_dna_team_behaviour
            ORDER BY club_name, venue;
        """)

        results = cursor.fetchall()

        cursor.close()

        return results

    except psycopg2.Error as error:
        st.error("Could not retrieve club behaviour.")
        st.error(str(error))

        return []


from branding.club_branding import get_club_branding


# ==========================================
# RETRIEVE COMPETITION OVERVIEW
# ==========================================

def get_competition_overview(connection):

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM vw_halftime_dna_overview;
        """)

        results = cursor.fetchall()

        cursor.close()

        return results

    except psycopg2.Error as error:
        st.error("Could not retrieve competition overview.")
        st.error(str(error))

        return []

# GOALLENS VISUAL IDENTITY
# ==========================================

st.markdown("""
<style>
    .stApp {
        background-color: #101713;
        color: #F1F5F2;
    }

    h1, h2, h3 {
        color: #F1F5F2;
    }

    p, li {
        color: #B8C5BD;
    }

    [data-testid="stSidebar"] {
        background-color: #17231C;
    }

    [data-testid="stHeader"] {
        background-color: #101713;
    }

    /* GoalLens metric styling */

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #F1F5F2 !important;
    font-weight: 700 !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] * {
    color: #B8C5BD !important;
}

[data-testid="stMetricDelta"],
[data-testid="stMetricDelta"] * {
    color: #16A36A !important;
}
</style>
""", unsafe_allow_html=True)

# Main title
st.title("⚽ GoalLens")

st.subheader("HALF-TIME DNA")

st.caption("Football is more than 90 minutes.")

# Introduction
st.markdown("""
Welcome to GoalLens Half-Time DNA.

Explore how football clubs behave after half-time:
- Protecting a lead
- Recovering from a losing position
- Managing match outcomes
""")

# ==========================================
# COMPETITION OVERVIEW
# ==========================================

st.divider()

st.header("Premier League | 2026/27")

st.caption("Half-time match intelligence")


# ==========================================
# DATABASE CONNECTION AND DATA RETRIEVAL
# ==========================================

connection = get_database_connection()

if connection:

    try:
        overview_results = get_competition_overview(connection)
        club_results = get_club_behaviour(connection)

        st.write("Club records retrieved:", len(club_results))

        if overview_results:

            completed_matches = overview_results[0][3]
            home_leading = overview_results[0][4]
            away_leading = overview_results[0][5]
            level_at_halftime = overview_results[0][6]
          # Lead protection data
            home_leads_protected = overview_results[0][7]
            away_leads_protected = overview_results[0][8]
          # Points dropped data
            home_points_dropped = overview_results[0][11]
            away_points_dropped = overview_results[0][12]
            home_protection_rate = float(overview_results[0][9])
            away_protection_rate = float(overview_results[0][10])

            st.success("GoalLens database connection successful!")

        else:
            st.warning("No competition data found.")

            completed_matches = 0
            home_leading = 0
            away_leading = 0
            level_at_halftime = 0

    finally:
        connection.close()

else:
    completed_matches = 0
    home_leading = 0
    away_leading = 0
    level_at_halftime = 0



# KPI cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Completed Matches",
        value=completed_matches
    )

with col2:
    st.metric(
        label="Home Teams Leading",
        value=home_leading
    )

with col3:
    st.metric(
        label="Away Teams Leading",
        value=away_leading
    )

with col4:
    st.metric(
        label="Level at Half-Time",
        value=level_at_halftime
    )


# ==========================================
# LEAD PROTECTION COMPARISON
# ==========================================

st.divider()

st.header("Lead Protection Analysis")

st.caption("How often do teams protect a half-time lead?")

# Prepare chart data

home_lead_opportunities = overview_results[0][4]
away_lead_opportunities = overview_results[0][5]

venues = [
    f"Home ({home_leads_protected}/{home_lead_opportunities})",
    f"Away ({away_leads_protected}/{away_lead_opportunities})"
]

protection_rates = [
    home_protection_rate,
    away_protection_rate
]

# Create chart
fig = go.Figure(
    data=[
        go.Bar(
            x=venues,
            y=protection_rates,
            text=[f"{rate:.1f}%" for rate in protection_rates],
            textposition="auto"
        )
    ]
)

# Chart appearance
fig.update_layout(
    title="Home vs Away Lead Protection",
    yaxis_title="Protection Rate (%)",
    yaxis_range=[0, 100],
    template="plotly_dark",
    height=400
)

# Display chart
st.plotly_chart(fig, use_container_width=True)

# ==========================================
# DATABASE CONNECTION TEST
# ==========================================

connection = get_database_connection()

if connection:

    try:
        overview_results = get_competition_overview(connection)

        if overview_results:
            completed_matches = overview_results[0][3]
            home_leading = overview_results[0][4]
            away_leading = overview_results[0][5]
            level_at_halftime = overview_results[0][6]
            home_leads_protected = overview_results[0][7]
            away_leads_protected = overview_results[0][8]
            home_protection_rate = float(overview_results[0][9])
            away_protection_rate = float(overview_results[0][10])

            st.success("GoalLens database connection successful!")


        else:
            st.warning("No competition data found.")

    finally:
        connection.close()
        st.info("Database connection closed.")


# ==========================================
# POINTS DROPPED ANALYSIS
# ==========================================

st.divider()

st.header("Points Dropped Analysis")

st.caption("Points lost after leading at half-time")

# Prepare chart data
venues = ["Home", "Away"]

points_dropped = [
    home_points_dropped,
    away_points_dropped
]

# Create chart
fig_points = go.Figure(
    data=[
        go.Bar(
            x=venues,
            y=points_dropped,
            text=points_dropped,
            textposition="auto"
        )
    ]
)

# Chart appearance
fig_points.update_layout(
    title="Home vs Away Points Dropped",
    yaxis_title="Points Dropped",
    yaxis_range=[0, max(points_dropped + [1]) + 2],
    template="plotly_dark",
    height=400
)

# Display chart
st.plotly_chart(fig_points, use_container_width=True)


# ==========================================
## ==========================================
# CLUB BEHAVIOUR COMPARISON
# ==========================================

st.divider()

st.header("Club Behaviour Intelligence")

st.caption("Compare how clubs behave at home and away.")

if club_results:

    columns = [
        "Club",
        "Venue",
        "Matches",
        "HT Leads",
        "Leads Protected",
        "Leads Drawn",
        "Leads Lost",
        "Points Dropped",
        "Comeback Opportunities",
        "Comeback Wins",
        "Avoided Defeats",
        "Lead Protection %",
        "Comeback Win %",
        "Avoided Defeat %"
    ]

    club_df = pd.DataFrame(
        club_results,
        columns=columns
    )

    st.write(f"Total club records: {len(club_df)}")

    # Create a display copy
    display_df = club_df.copy()

    percentage_columns = [
        "Lead Protection %",
        "Comeback Win %",
        "Avoided Defeat %"
    ]

    for column in percentage_columns:

        display_df[column] = display_df[column].apply(
            lambda value: "N/A" if pd.isna(value) else f"{value:.1f}%"
        )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )
   
# ==========================================
# HOME VS AWAY LEAD PROTECTION CHART
# ==========================================

st.divider()

st.subheader("Home vs Away: Lead Protection")

st.caption(
    "Compare performance and evidence across clubs."
)

home_data = club_df[
    (club_df["Venue"] == "Home") &
    (club_df["HT Leads"] > 0)
].copy()

away_data = club_df[
    (club_df["Venue"] == "Away") &
    (club_df["HT Leads"] > 0)
].copy()

# Sort clubs alphabetically for easier comparison
home_data = home_data.sort_values("Club")
away_data = away_data.sort_values("Club")

fig = go.Figure()

# HOME PERFORMANCE
fig.add_trace(go.Bar(
    x=home_data["Lead Protection %"],
    y=home_data["Club"],
    name="Home",
    orientation="h",
    marker_color="#16A36A",
    text=[
    f"{rate:.0f}% ({protected}/{leads})"
    if rate > 0 else ""
    for rate, protected, leads in zip(
        home_data["Lead Protection %"],
        home_data["Leads Protected"],
        home_data["HT Leads"]
    )
     ],
    textposition="outside",
    textfont=dict(color="white", size=10),
    hovertemplate=(
        "<b>%{y}</b><br>"
        "Home protection: %{x:.1f}%"
        "<extra></extra>"
    )
))

# AWAY PERFORMANCE
fig.add_trace(go.Bar(
    x=away_data["Lead Protection %"],
    y=away_data["Club"],
    name="Away",
    orientation="h",
    marker_color="#4C91D8",
    text=[
    f"{rate:.0f}% ({protected}/{leads})"
    if rate > 0 else ""
    for rate, protected, leads in zip(
        away_data["Lead Protection %"],
        away_data["Leads Protected"],
        away_data["HT Leads"]
    )
     ],
    textposition="outside",
    textfont=dict(color="white", size=10),
    hovertemplate=(
        "<b>%{y}</b><br>"
        "Away protection: %{x:.1f}%"
        "<extra></extra>"
    )
))

fig.update_layout(
    barmode="group",
    height=680,
    template="plotly_dark",
    paper_bgcolor="#101713",
    plot_bgcolor="#101713",
    xaxis=dict(
        title="Lead Protection (%)",
        range=[0, 125],
        ticksuffix="%",
        showgrid=True,
        gridcolor="#29372F"
    ),
    yaxis=dict(
        title="",
        autorange="reversed",
        tickfont=dict(
            color="#F1F5F2",
            size=11
        )
    ),
    legend=dict(
        orientation="h",
        y=1.05,
        x=0,
        font=dict(color="white")
    ),
    margin=dict(
        l=10,
        r=100,
        t=55,
        b=45
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# GOALLENS CLUB BEHAVIOUR EXPLORER
# ==========================================

st.divider()

st.header("Club Behaviour Explorer")

st.caption(
    "Select a club to explore its Home and Away behaviour."
)

# Club selection
club_names = sorted(club_df["Club"].unique())

selected_club = st.selectbox(
    "Select a football club",
    club_names
)
# Retrieve selected club branding from PostgreSQL
club_branding = get_club_branding(selected_club)


# Retrieve selected club's records
selected_data = club_df[
    club_df["Club"] == selected_club
]

# Separate Home and Away records
home_row = selected_data[
    selected_data["Venue"] == "Home"
].iloc[0]

away_row = selected_data[
    selected_data["Venue"] == "Away"
].iloc[0]



# ==========================================

# ==========================================
# GOALLENS DYNAMIC CLUB BRANDING
# ==========================================

if club_branding:

    club_id = club_branding["club_id"]
    club_name = club_branding["club_name"]
    badge_path = club_branding["badge_path"]

    club_colour = club_branding["primary_colour"] or "#16A36A"
    secondary_colour = club_branding["secondary_colour"] or "#FFFFFF"
    accent_colour = club_branding["accent_colour"] or "#1C2C5B"

    # Load and encode the selected club badge
    if badge_path and badge_path.is_file():

        with open(badge_path, "rb") as image_file:
            club_badge_base64 = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

    else:
        club_badge_base64 = None
        st.warning(f"Badge not found for {club_name}.")

else:
    club_id = None
    club_name = selected_club
    club_colour = "#16A36A"
    secondary_colour = "#FFFFFF"
    accent_colour = "#1C2C5B"
    club_badge_base64 = None


st.write("Primary colour:", club_colour)
st.write("Secondary colour:", secondary_colour)

st.html(
    f"""
    <div style="
        position: relative;
        overflow: hidden;
        padding: 30px 40px;
        border-radius: 14px;
background:
    radial-gradient(
        ellipse at 8% 50%,
        {club_colour}CC 0%,
        {club_colour}77 28%,
        {club_colour}22 55%,
        transparent 75%
    ),
    radial-gradient(
        ellipse at 55% 50%,
        {secondary_colour}66 0%,
        {secondary_colour}33 30%,
        transparent 65%
    ),
    linear-gradient(
        110deg,
        #17211c,
        #101713
    );

        border: 1px solid #29372f;
        box-shadow: inset 0 0 35px rgba(0,0,0,0.25);
        margin: 20px 0 30px 0;
    ">
        <div style="
            color: #16A36A;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 3px;
            margin-bottom: 14px;
        ">
            GOALLENS / CLUB INTELLIGENCE
        </div>

        <div style="
             display: flex;
             align-items: center;
             gap: 26px;
             margin-bottom: 8px;
         ">
             <img
             src="data:image/png;base64,{club_badge_base64}"
             style="
                 width: 90px;
                 height: 90px;
                 object-fit: contain;
             "
         >

         <div style="
             color: #F1F5F2;
             font-size: 34px;
             font-weight: 700;
         ">
             {selected_club}
         </div>
  </div>

        <div style="
            color: #B8C5BD;
            font-size: 14px;
            letter-spacing: 1px;
        ">
            HALF-TIME DNA · PREMIER LEAGUE · 2026/27
        </div>
    </div>
   
    """
)


# Function to format percentages
def format_percentage(value):

    if pd.isna(value):
        return "N/A"

    return f"{value:.1f}%"


# Display Home and Away side by side
home_col, away_col = st.columns(2)


with home_col:

    st.subheader("🏠 Home Behaviour")

    st.metric(
        "Lead Protection",
        format_percentage(home_row["Lead Protection %"]),
        help="Percentage of half-time leads converted into wins."
    )

    st.metric(
        "Leads Protected",
        f"{home_row['Leads Protected']} / {home_row['HT Leads']}"
    )

    st.metric(
    "Comeback Wins",
    (
        f"{home_row['Comeback Wins']} / "
        f"{home_row['Comeback Opportunities']}"
        if home_row["Comeback Opportunities"] > 0
        else "N/A"
    )
)

    st.metric(
        "Avoided Defeats",
        home_row["Avoided Defeats"]
    )

    st.caption(
        f"Completed matches: {home_row['Matches']}"
    )


with away_col:

    st.subheader("✈️ Away Behaviour")

    st.metric(
        "Lead Protection",
        format_percentage(away_row["Lead Protection %"]),
        help="Percentage of half-time leads converted into wins."
    )

    st.metric(
        "Leads Protected",
        f"{away_row['Leads Protected']} / {away_row['HT Leads']}"
    )

    st.metric(
    "Comeback Wins",
    (
        f"{away_row['Comeback Wins']} / "
        f"{away_row['Comeback Opportunities']}"
        if away_row["Comeback Opportunities"] > 0
        else "N/A"
    )
)

    st.metric(
        "Avoided Defeats",
        away_row["Avoided Defeats"]
    )

    st.caption(
        f"Completed matches: {away_row['Matches']}"
    )

st.caption(
    "Labels show protection percentage and protected leads "
    "out of total opportunities. Small samples should be "
    "treated as exploratory evidence."
)
