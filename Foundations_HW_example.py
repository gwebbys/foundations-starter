#-----------------------------------------------------------
#        Name:
#        Peers:
#        References:
#-----------------------------------------------------------

z = ("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")

def rpc():
    global player1points
    global player2points
    player1points =0
    player2points =0
    
    
    i = 0
    
    while i < 3:
        x = input("Player 1-- rock, paper, or scissors? ")
        print(z)
        y = input("Player 2-- rock, paper or scissors? ")
        
        if x == "rock" and y == "paper":
            print("Paper beats rock! Player 2 wins!\n")
            player2points = player2points + 1
            i +=1
          
            
        if x == "rock" and y == "scissors":
            print("Rock beats scissors! Player 1 wins!\n")
            player1points = player1points + 1
            i +=1
            
            
        if x == "scissors" and y == "rock":
            print("Rock beats scissors! Player 2 wins!\n")
            player2points = player2points + 1
            i +=1
            
        if x == "scissors" and y == "paper":
            print("Scissors beats paper! Player 1 wins!\n")
            player1points = player1points + 1
            i +=1
            
        if x == y:
            print("Both players chose x. It's a tie! Try again.\n")

            
        if x == "paper" and y == "rock":
            print("Paper beats rock! Player 1 wins.\n")
            player1points = player1points + 1
            i +=1
            
        if x == "paper" and y == "scissors":
            print("Scissors beats paper! Player 2 wins.\n")
            player2points = player2points + 1
            i +=1
            
        print("Score:" + str(player1points) + "-" + str(player2points))

def main():
    """
    This is where you will create the rock paper scissors game.
    There are no parameters that you need. Follow the tasks on
    README.md for instructions
    """
    rpc()
   
    print("Final score:" + str(player1points) + "-" + str(player2points))
    print("**************************************\n")
    x = input("Want to play again? yes/no \n\n\n")

    while x == "yes":
          rpc()
    
    if x == "no":
        print("Thanks for playing!")
        


    
if __name__ == "__main__":
    main()

