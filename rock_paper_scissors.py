import random

player_moves = []
player_wins = 0

machine_moves = []
machine_wins = 0

while True:
    system = random.randint(0, 1)
    played = ""

    if system <= int(33 / 100):
        played = "rock!"
    elif system < int(66 / 100):
        played = "paper!"
    else:
        played = "scissors!"

    player_choice = input("Choose: rock, paper, scissors, quit, highscore: ")

    # Player chose rock
    if player_choice == "rock":

        # Machine moves
        if played == "paper!":  # Machine played paper
            print(f"The machine played {played}")  # Game result
            print("You win!")  # Game result
            player_moves.append(player_choice)  # Save your moves
            player_wins += 1  # Add to local highscore

        elif played == "rock!":  # Machine played rock
            print(f"The machine played {played}")  # Game result
            print("Tie!")  # Game result
            machine_moves.append(played)  # Save machine moves
            player_moves.append(player_choice)  # Save player moves

        elif played == "scissors!":  # Machine played scissors
            print(f"The machine played {played}")  # Game result
            print("You lose!")  # Game result
            machine_moves.append(played)  # Save machine moves
            machine_wins += 1  # Add to local highscore

    # Player chose paper
    elif player_choice == "paper":

        # Machine moves
        if played == "paper!":  # Machine played paper
            print(f"The machine played {played}")  # Game result
            print("Tie!")  # Game result
            machine_moves.append(played)  # Save machine moves
            player_moves.append(player_choice)  # Save player moves

        elif played == "rock!":  # Machine played rock
            print(f"The machine played {played}")  # Game result
            print("You win!")  # Game result
            player_moves.append(player_choice)  # Save your moves
            player_wins += 1  # Add to local highscore

        elif played == "scissors!":  # Machine played scissors
            print(f"The machine played {played}")  # Game result
            print("You lose!")  # Game result
            machine_moves.append(played)  # Save machine moves
            machine_wins += 1  # Add to local highscore

    # Player chose scissors
    elif player_choice == "scissors":

        # Machine moves
        if played == "paper!":  # Machine played paper
            print(f"The machine played {played}")  # Game result
            print("You win!")  # Game result
            player_moves.append(player_choice)  # Save your moves
            player_wins += 1  # Add to local highscore

        elif played == "rock!":  # Machine played rock
            print(f"The machine played {played}")  # Game result
            print("You lose!")  # Game result
            machine_moves.append(played)  # Save machine moves
            machine_wins += 1  # Add to local highscore

        elif played == "scissors!":  # Machine played scissors
            print(f"The machine played {played}")  # Game result
            print("Tie!")  # Game result
            machine_moves.append(played)  # Save machine moves
            player_moves.append(player_choice)  # Save player moves

    # Player chose to quit
    elif player_choice == "quit":
        break

    # Player chose to view the highscore
    elif player_choice == "highscore":
        print(f"Player moves: {player_moves}")
        print(f"Machine moves: {machine_moves}")
        print("----------")
        print(f"Player wins: {player_wins}")
        print(f"Machine wins: {machine_wins}")