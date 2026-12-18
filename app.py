import os

import streamlit as st
from supabase import Client, create_client

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Game Leaderboard",
    page_icon="🏆",
    layout="centered"
)

# SUPABASE CONNECTION
def get_supabase_client() -> Client:
    """Create a Supabase client using local Streamlit secrets or environment variables."""
    supabase_url = st.secrets.get("SUPABASE_URL", os.getenv("SUPABASE_URL", ""))
    supabase_key = st.secrets.get(
        "SUPABASE_PUBLISHABLE_KEY",
        os.getenv("SUPABASE_PUBLISHABLE_KEY", "")
    )

    if not supabase_url or not supabase_key:
        st.error(
            "Supabase is not configured yet. Add SUPABASE_URL and "
            "SUPABASE_PUBLISHABLE_KEY to your local Streamlit secrets "
            "or your Streamlit Cloud app secrets."
        )
        st.stop()

    return create_client(supabase_url, supabase_key)


supabase: Client = get_supabase_client()

# DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #10121b;
}
h1, h2, h3, p, label {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.title("🏆 GAME LEADERBOARD")
st.caption("Compete. Score. Climb the rankings.")
st.divider()

# PLAYER REGISTRATION
st.subheader("🎮 Register a score")

with st.form("player_form"):
    name = st.text_input("Player name")
    score = st.number_input("Player score", min_value=0, step=10)
    submitted = st.form_submit_button("Submit score")

    if submitted:
        clean_name = name.strip()
        if clean_name:
            try:
                supabase.table("players").insert({
                    "name": clean_name,
                    "score": int(score)
                }).execute()
                st.success(f"Score submitted for {clean_name}!")
            except Exception as error:
                st.error(f"Could not submit your score: {error}")
        else:
            st.error("Please enter a player name.")

st.divider()

# RANKING SYSTEM
def get_rank(player_score: int) -> str:
    if player_score >= 1000:
        return "LEGEND 🏆"
    elif player_score >= 500:
        return "PRO 🥇"
    elif player_score >= 100:
        return "BEGINNER 🎮"
    return "ROOKIE ⭐"


# LEADERBOARD
st.subheader("🥇 Current leaderboard")

try:
    response = (
        supabase.table("players")
        .select("name, score")
        .execute()
    )

    # Keep each player's highest score, matching the original SQLite behaviour.
    best_scores = {}
    for player in response.data:
        player_name = player["name"]
        player_score = player["score"]
        best_scores[player_name] = max(
            best_scores.get(player_name, 0),
            player_score
        )

    players = sorted(
        best_scores.items(),
        key=lambda player: (-player[1], player[0].lower())
    )

    if players:
        st.metric("Registered players", len(players))
        for position, (player_name, player_score) in enumerate(players, start=1):
            rank = get_rank(player_score)
            st.markdown(
                f"**#{position} — {player_name}**  \n"
                f"{player_score:,} points · {rank}"
            )
            st.divider()
    else:
        st.info("No players yet. Be the first to register!")

except Exception as error:
    st.error(f"Could not load the leaderboard: {error}")

st.caption("Game Leaderboard System | Built with Python and Supabase")
