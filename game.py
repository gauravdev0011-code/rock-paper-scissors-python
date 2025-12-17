def main(): 
    print("Welcome to Rock, Paper, and Scissors Game")

    choices = {"1":"Rock", "2": "Paper", "3": "Scissors"}

    player1_wins = 0
    player2_wins = 0
    draws = 0

    while True: 
        while True:
            choice1 = (input(" Player1: Press 1 for Rock, 2 for paper , 3 for Scissors: "))
            if choice1 in ("1","2","3"):
                break
            print("Invailed Input.Press 1,2 or 3")


        while True:
            choice2 = (input("Player2: Press 1 for Rock, 2 for paper , 3 for Scissors1: "))
            if choice2 in ("1","2","3"):
                break
            print("Invailed Input.Press 1,2 or 3")



        print(f"Player1 chose {choices[choice1]}")
        print(f"Player2 chose {choices[choice2]}")


        if choice1==choice2:
            print("This is draw")
            draws += 1
        elif (choice1 == "1" and choice2 == "2") or \
             (choice1 == "2" and choice2 == "3") or \
             (choice1 == "3" and choice2 == "1"):
            print("Player 2 wins this round")
            player2_wins += 1 
        else:
            print("Player 1 wins this round")
            player1_wins += 1

        new_game = input("Do you want to play next round?(yes/no): ").lower()
        if new_game != "yes":
            break
        
        
    print("Game over")
    print (f"Player 1 wins: {player1_wins}")
    print (f"Player 2 wins: {player2_wins}")
    print(f"draws: {draws}")


    if player1_wins > player2_wins:
        print("Overall winner : Player 1")
    elif player1_wins < player2_wins:
        print("Overall winner : Player 2")
    else:
        print("It is tie")

        
     
    
if __name__ == "__main__":
    main()
    
