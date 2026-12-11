#  INSTRUCTIONS:
#     The instructor will display the sentence "I am a very happy person" on the screen (or board), and then give the students two prompts. The first
#     prompt will ask the student to splice the sentence to say "I am very happy" and the second prompt will ask the student to splice the sentence
#     to say "I am a person." They can do this on paper, in Thonny, or whatever else feels convenient for them but allows them to write out their
#     answer. The students should try the task on their own at first and then work with a partner to make sure they got the same result.

#  Materials:  computer, slideshow, thonny, Google Doc, Notes, whiteboard, paper, literally anything to display the sentence and the answer

#  Learning Goals:
#    - Understand how to splice sentences with the [:] format
#          - And further understand what the left and right of the colon do
#    - Understand what the index is
#    - Feel confident concatenating sentences

#  Common Misconceptions:
#    - The biggest is probably the misunderstanding that the index starts at 1, when it actually starts at 0. This is important for the splicing
#      because the student needs to understand what number of the index allows for splicing

# ---------------------------------------------------------------------------------------------------------------------------------------------
#     String to splice:        "I am a very happy person"

   # identify the index of the sentence:
    # | I |   | a | m |   | a |   | v | e | r | y |   | h | a | p | p | y |   | p | e | r | s | o | n |
    #   0   1   2   3   4   5   6   7   8   9   10  11  12  13  14  15  16 17   18  19  20  21  22  23
    

# Task 1:    Make the string say "I am very happy"

    # They would hopefully do this by doing something like:
    # sentence = "I am a very happy person"
    # newsentence = sentence[:4] + sentence[6:17]
    # print(newsentence)


# Task 2:    Make the string say "I am a person"
