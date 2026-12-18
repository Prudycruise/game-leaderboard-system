
print("=== GAME LEADERBOARD SYSTEM ===")

players = []

number_of_players = int(input("How many players? "))

for i in range(number_of_players):
    print(f"\nPlayer {i + 1}")

    name = input("Enter player name: ").strip()
    score = int(input("Enter score: "))

    players.append({
        "name": name,
        "score": score
    })

# Sort players from highest to lowest score
players.sort(key=lambda player: player["score"], reverse=True)

# Display leaderboard
print("\n===== LEADERBOARD =====")

for position, player in enumerate(players, start=1):

    score = player["score"]

    if score >= 1000:
        rank = "LEGEND"
    elif score >= 500:
        rank = "PRO"
    elif score >= 100:
        rank = "BEGINNER"
    else:
        rank = "ROOKIE"

    print(
        f"{position}. {player['name']} | "
        f"{score} points | {rank}"
    )

print("\n=== END OF LEADERBOARD ===")
