import random

def roll_dice():
    return random.randint(1, 6)

def play_game():
    print("🎲 Welcome to the Dice Rolling Game!")
    
    while True:
        input("Press Enter to roll the dice...")
        dice = roll_dice()
        print(f"You rolled a {dice}!")

        play_again = input("Do you want to roll again? (y/n): ").lower()
        if play_again != "y":
            print("Thanks for playing! Goodbye 👋")
            break

if __name__ == "__main__":
    play_game()
