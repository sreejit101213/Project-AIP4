import random

choices = ["rock", "paper", "scissors"]

def get_winner(player, ai):
    if player == ai:
        return "draw"
    elif (player == "rock" and ai == "scissors") or \
         (player == "paper" and ai == "rock") or \
         (player == "scissors" and ai == "paper"):
        return "player"
    else:
        return "ai"

def ai_move(player_history):
    if not player_history:
        return random.choice(choices)

    most_common = max(set(player_history), key=player_history.count)

    if most_common == "rock":
        return "paper"
    elif most_common == "paper":
        return "scissors"
    else:
        return "rock"

def play_match():
    player_score = 0
    ai_score = 0
    player_history = []

    print("🎮 Rock Paper Scissors - Best of 5")
    print("First to 3 wins!")

    while player_score < 3 and ai_score < 3:
        player = input("\nEnter rock, paper, or scissors: ").lower()

        if player not in choices:
            print("❌ Invalid choice. Try again.")
            continue

        ai = ai_move(player_history)
        player_history.append(player)

        print(f"🤖 AI chose: {ai}")

        result = get_winner(player, ai)

        if result == "draw":
            print("🤝 Draw! Replay round.")
        elif result == "player":
            player_score += 1
            print("✅ You win this round!")
        else:
            ai_score += 1
            print("❌ AI wins this round!")

        print(f"Score -> You: {player_score} | AI: {ai_score}")

    # Final result
    if player_score == 3:
        print("\n🏆 You win the match!")
    else:
        print("\n💀 AI wins the match!")

def main():
    while True:
        play_match()
        again = input("\nPlay again? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()