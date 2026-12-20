import random


OPTIONS = ("rock", "paper", "scissors")


def main():
    score = 0

    while True:
        player_choice = input("Choose rock, paper, or scissors: ").strip().lower()
        while player_choice not in OPTIONS:
            print("Invalid option. Please choose rock, paper, or scissors.")
            player_choice = input("Choose rock, paper, or scissors: ").strip().lower()

        opponent_choice = random.choice(OPTIONS)
        print(f"Your opponent chose {opponent_choice}.")

        if player_choice == opponent_choice:
            print("It's a tie!")
        elif (
            (player_choice == "rock" and opponent_choice == "scissors")
            or (player_choice == "paper" and opponent_choice == "rock")
            or (player_choice == "scissors" and opponent_choice == "paper")
        ):
            print("You won!")
            score += 1
        else:
            print("You lost!")

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        while play_again not in ("yes", "no"):
            print("Please enter yes or no.")
            play_again = input("Do you want to play again? (yes/no): ").strip().lower()

        if play_again == "no":
            break

    print(f"Your score: {score}")


if __name__ == "__main__":
    main()
