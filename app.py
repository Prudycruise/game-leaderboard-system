import sqlite3
import streamlit as st

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Game Leaderboard",
    page_icon="🏆",
    layout="centered"
)

# DATABASE
connection = sqlite3.connect("leaderboard.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    score INTEGER NOT NULL
)
""")

connection.commit()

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
    score = st.number_input(
        "Player score",
        min_value=0,
        step=10
    )

    submitted = st.form_submit_button("Submit score")

    if submitted:
        if name.strip():
            cursor.execute(
                "INSERT INTO players (name, score) VALUES (?, ?)",
                (name.strip(), score)
            )
            connection.commit()
            st.success(f"Score submitted for {name.strip()}!")
        else:
            st.error("Please enter a player name.")

st.divider()

# RANKING SYSTEM
def get_rank(score):
    if score >= 1000:
        return "LEGEND 🏆"
    elif score >= 500:
        return "PRO 🥇"
    elif score >= 100:
        return "BEGINNER 🎮"
    else:
        return "ROOKIE ⭐"

# LEADERBOARD
st.subheader("🥇 Current leaderboard")

cursor.execute("""
SELECT name, MAX(score) AS best_score
FROM players
GROUP BY name
ORDER BY best_score DESC, name ASC
""")

players = cursor.fetchall()

if players:
    st.metric("Registered players", len(players))

    for position, (player_name, player_score) in enumerate(players, start=1):
        rank = get_rank(player_score)

        st.markdown(
            f"**#{position} — {player_name}**  \\n"
            f"{player_score:,} points · {rank}"
        )
        st.divider()
else:
    st.info("No players yet. Be the first to register!")

connection.close()

st.caption("Game Leaderboard System | Built with Python")
