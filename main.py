
import random
import time

BOT_NAMES = [
    "Messi10", "Ronaldo7", "Ninja",
    "Shadow", "SpeedKing", "Ghost",
    "BlueWolf", "PlayerX", "Legend"
]

team_score = 0
bots = []

def add_bots(amount):
    for _ in range(amount):
        name = random.choice(BOT_NAMES) + str(random.randint(1, 999))
        bots.append(name)

    print(f"\nAdded {amount} simulated bots!")

def add_team_points(points):
    global team_score
    team_score += points
    print(f"\nTeam earned {points} points!")

def show_dashboard():
    print("\n===== KAHOOT SIMULATOR =====")
    print("Team score:", team_score)
    print("Simulated players:", len(bots))

    print("\nPlayers:")
    for bot in bots:
        print("-", bot)

while True:
    print("\n1. Add random bots")
    print("2. Add team points")
    print("3. Show dashboard")
    print("4. Exit")

    choice = input("\nChoose: ")

    if choice == "1":
        amount = int(input("Number of bots: "))
        if 1 <= amount <= 100:
            add_bots(amount)
        else:
            print("Choose between 1 and 100.")

    elif choice == "2":
        points = int(input("Points to add: "))
        if points > 0:
            add_team_points(points)

    elif choice == "3":
        show_dashboard()

    elif choice == "4":
        break

    else:
        print("Invalid choice!")
