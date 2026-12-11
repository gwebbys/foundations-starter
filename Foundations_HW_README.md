# Rock Paper Scissors -- Homework


## Overview
In this homework you will create a functioning game of rock paper scissors using functions, loops, and if/elif/else statements. The goal is to create the game between two players who choose between rock, paper, or scissors for each round. You will have to code a way to determine wins, losses, and ties and make sure that the game lasts a total of 3 non-tied rounds.

## Task 1: Player scores
Because this is a game, we want to keep a running score of each players' points. Start in the rpc function by setting a global variable for player1points and player2points. To start, set them both equal to 0.

## Task 2: The while loop
Still within the rpc function, create a while loop that runs 3 times because there should be 3 rounds total (unless there is a tie). You can use the variable i in your while loop, and make sure that outside of your while loop you set i to 0. The i will act as a counter that counts how many rounds have been played and will become helpful once we start defining wins, losses, and ties.

Within your loop, ask each player to input either rock, paper, or scissors. Make sure to input a way to clear the screen so that the second player does not see what the first player typed in. 

## Task 3: If statements and points
You will now begin to define wins. Remember that rock beats scissors, scissors beats paper, and paper beats rock. Make sure that the function tells the user who won. For example, if Player 1 inputted paper, and Player 2 inputted scissors, the function should write out: "Scissors beats paper! Player 2 wins!"

Make sure to add a point to the winner every round.

** Also, VERY IMPORTANT NOTE!! **


