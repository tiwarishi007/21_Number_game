
import random


def get_valid_choice(prompt, valid_choices):
    """Get and validate numerical input."""
    while True:
        try:
            choice = int(input(prompt))

            if choice in valid_choices:
                return choice

            print(f"Please choose one of: {valid_choices}")

        except ValueError:
            print("Invalid input! Please enter a number.")


def display_scoreboard(scores):
    """Display the scoreboard."""
    print("\n================================")
    print("          SCOREBOARD")
    print("================================")

    if not scores:
        print("No games played yet.")
    else:
        for player, wins in scores.items():
            print(f"{player}: {wins} win(s)")

    print("================================")


def play_game(scores):

    print("\n================================")
    print("       21 NUMBER GAME")
    print("================================")

    print("\nRules:")
    print("1. Players take turns choosing numbers.")
    print("2. You can choose 1, 2, or 3 numbers per turn.")
    print("3. The player who says 21 loses.")

    print("\nChoose Game Mode:")
    print("1. Human vs Human")
    print("2. Human vs Computer")

    game_mode = get_valid_choice(
        "Enter your choice (1 or 2): ",
        [1, 2]
    )

    player1 = input("Enter Player 1 name: ").strip()

    if not player1:
        player1 = "Player 1"

    if game_mode == 1:
        player2 = input("Enter Player 2 name: ").strip()

        if not player2:
            player2 = "Player 2"

    else:
        player2 = "Computer"

        print("\nChoose Difficulty:")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")

        difficulty = get_valid_choice(
            "Choose difficulty (1, 2, or 3): ",
            [1, 2, 3]
        )

    current_number = 1
    game_running = True

    if game_mode == 2:

        print("\nWho should start?")
        print("1. You")
        print("2. Computer")

        starting_player = get_valid_choice(
            "Choose (1 or 2): ",
            [1, 2]
        )

        current_player = starting_player

    else:
        current_player = 1

    print(f"\n{player1} vs {player2}")
    print("Game starts!")

    while game_running:

        if current_player == 1:
            current_name = player1
        else:
            current_name = player2

        print(f"\n{current_name}'s turn")

        # Human player's turn
        if current_player == 1 or game_mode == 1:

            choice = get_valid_choice(
                "Choose 1, 2, or 3 numbers: ",
                [1, 2, 3]
            )

        # Computer player's turn
        else:

            strategic_choice = 4 - ((current_number - 1) % 4)

            if difficulty == 1:
                # Easy: Random choice
                choice = random.randint(1, 3)

            elif difficulty == 2:
                # Medium: Mix of strategic and random choices
                if (
                    starting_player == 1
                    and random.random() < 0.5
                ):
                    choice = strategic_choice
                else:
                    choice = random.randint(1, 3)

            else:
                # Hard: Optimal strategy when playing second
                if starting_player == 1:
                    choice = strategic_choice
                else:
                    choice = random.randint(1, 3)

            # Do not choose more numbers than remain
            choice = min(choice, 22 - current_number)

            print(f"Computer chooses {choice} numbers.")

        # Display the selected numbers
        for _ in range(choice):

            print(current_number)

            if current_number == 21:

                print(f"\n{current_name} said 21 and loses!")

                # Determine the winner
                if current_player == 1:
                    winner = player2
                else:
                    winner = player1

                game_running = False
                break

            current_number += 1

        if not game_running:
            break

        # Switch players
        if current_player == 1:
            current_player = 2
        else:
            current_player = 1

    print("\n================================")
    print("          GAME OVER")
    print("================================")

    print(f"Winner: {winner}")

    # Update scoreboard
    scores[winner] = scores.get(winner, 0) + 1

    display_scoreboard(scores)


def main():

    scores = {}

    while True:

        play_game(scores)

        play_again = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if play_again not in ["yes", "y"]:
            print("\nThanks for playing!")
            display_scoreboard(scores)
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
