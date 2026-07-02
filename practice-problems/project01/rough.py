import random

user_score = 0
computer_score = 0

# Mapping shortcuts to full names for cleaner printing
names = {"s": "Snake", "w": "Water", "g": "Gun"}

# Win/Loss rules dictionary: key beats value
rules = {
    "s": "w",  # Snake beats Water
    "w": "g",  # Water beats Gun
    "g": "s"   # Gun beats Snake
}

print("--- WELCOME TO SNAKE, WATER, GUN ---")

while True:
    user_choice = input("\nEnter choice [S: Snake, W: Water, G: Gun, E: Exit]: ").lower()

    if user_choice == "e":
        break

    if user_choice not in names:
        print("Invalid choice! Please try again.")
        continue  # Skips the rest of the loop and asks again

    # Pick a random key directly from our choices list
    computer_choice = random.choice(["s", "w", "g"])
    print(f"Computer chose {names[computer_choice]}.")

    # Game Logic Evaluation
    if user_choice == computer_choice:
        print("It's a Draw! 🤝")
        
    elif rules[user_choice] == computer_choice:
        print("You Win! 🎉")
        user_score += 1
        
    else:
        print("You Lose! 😢")
        computer_score += 1

print("\n=== GAME OVER ===")
print(f"Your Final Score: {user_score} | Computer Final Score: {computer_score}")
