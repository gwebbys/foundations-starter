# Rock Paper Scissors -- Homework


## Overview
In this homework you will create a functioning game of rock paper scissors using functions, loops, and if/elif/else statements. The goal is to create the game between two players who choose between rock, paper, or scissors for each round. You will have to code a way to determine wins, losses, and ties and make sure that the game lasts a total of 3 non-tied rounds.

## Task 1: Player scores
Because this is a game, we want to keep a running score of each players' points. Start in the rpc function by setting a global variable for player1points and player2points. To start, set them both equal to 0.

## Task 2: The while loop
You will see a while loop that should run 3 times. Within the loop, ask each player to input either rock, paper, or scissors. Make sure to input a way to clear the screen so that the second player does not see what the first player typed in. 

Note: The i will act as a vessel that counts and stores how many rounds have been played and will become helpful once we start defining wins, losses, and ties. 


## Task 3: If statements and points
You will now begin to define wins. Remember that rock beats scissors, scissors beats paper, and paper beats rock. Make sure that the function tells the user who won. For example, if Player 1 inputted paper, and Player 2 inputted scissors, the function should write out: "Scissors beats paper! Player 2 wins!"

Make sure to add a point to the winner every round.

** Also, VERY IMPORTANT NOTE!! **
Each time you establish a winner of the round, you must add 1 to the i. Like discussed before, the i acts as a round counter. To ensure that our game only lasts 3 rounds, you must add 1 to i so it recognizes when we have hit 3 rounds and ends the loop.

ALSO IMPORTANT: Because we don't want ties to count towards the three rounds, but instead want a "redo" round if they tie, the i WILL NOT CHANGE on tied rounds. Instead, tell the players that both of them chose the same thing and ask them to try again. You do not need to code any way to run the question again because the loop will continue  because you did not change i.

## Task 4: Scores
Each round should keep a current score that is created using the player1points and player2points variables that you created at the beginning. 

For the final score, go to the main function and print the final score using, once again, each players' individual points.

## Task 5: Asking to play again
Within the main function, ask the players if they want to play again. If the answer is yes, call rpc. If no, thank them for playing and the loop will end.

