print("===GAME LEADERBOARD SYSTEM===")
player = input("Enter your name: ")
print(f"Welcome, {player}!")

score = int(input("Enter your score: "))
print(f"{player} scored {score} points!")

if score >= 1000:
    print("Rank: LEGEND")
elif score >= 500:
    print("Rank: PRO")
elif score >= 100:
    print("Rank: BEGINNER")
else:
    print("Rank: ROOKIE")
