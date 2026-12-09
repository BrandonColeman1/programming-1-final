import random
 
 
class SlidePuzzle:
    def __init__(self):
        self.board = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, "_"]
        ]
 
    def print_board(self):
        # TODO: print the board in a readable way
        pass
 
    def slide(self, direction):
        moves = {"w": (-1, 0), "a": (0, -1), "s": (1, 0), "d": (0, 1)}
        if direction not in moves:
            return
        row_change, col_change = moves[direction]
        for row in range(3):
            for col in range(3):
                if self.board[row][col] == "_":
                    new_row = row + row_change
                    new_col = col + col_change
                    if 0 <= new_row < 3 and 0 <= new_col < 3:
                        self.board[row][col] = self.board[new_row][new_col]
                        self.board[new_row][new_col] = "_"
                    return
 
    def scramble(self, moves):
        # TODO: call slide with random directions many times
        pass
 
    def is_solved(self):
        return self.board == [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, "_"]
        ]
 
 
def main():
    puzzle = SlidePuzzle()
    puzzle.scramble(100)
 
    print("Sliding Puzzle")
    print("Use w/a/s/d to move the blank space.")
    print("Type quit to exit.")
 
    # TODO: game loop
 
 
main()
Requirements:

Complete the starter code.
Use the SlidePuzzle class.
Store a 3x3 board.
Use w, a, s, and d for movement.
Let the user type quit to stop.
Detect when the puzzle is solved.
Handle invalid input gracefully.
Question 4 – Grade Calculator
File: question4.cpp

Write a basic C++ grade calculator.

A class has:

Homework worth 80%
Final exam worth 20%
Requirements:

Ask the user for their homework average.
Ask the user for their final exam grade.
Calculate the final course percentage.
Determine the letter grade.
Print the final percentage and letter grade.
Print a custom message based on the letter grade.
Include the necessary #include directives.
Use int main().
Your program should compile and run.
Example Output:

Enter homework average: 92
Enter final exam grade: 80
 
Final percentage: 89.6
Letter grade: B
Nice work. You finished strong.
Suggested grading scale:

A: 90–100
B: 80–89
C: 70–79
D: 60–69
F: below 60
Question 5 – Reflection: Great Day
File: question5.md



What does a great day look like to you? Walk us through it. Where would you be, what would you do, and who would you spend it with? What details would make the day special to you? What could you do to have more days like that?



Write your first draft yourself, without AI. I want to hear your own thoughts in your own words. Once you have a draft, feel free to use AI to edit your writing or format it in Markdown.



Include an AI disclosure even for this reflection. A sentence is enough. For example, “I wrote the draft myself and used AI to fix typos and format the Markdown.” If you didn’t use AI, write “I did not use AI.”



Submission
Submit all files to a single GitHub repository:

question1.py
question2.py
question3.py
question4.cpp
question5.md
Your submission link should look like the following.

github.com/seward-classes/final-username
Each code file should include the question prompt as a comment at the top.

Each file must include an AI disclaimer indicating whether you used AI assistance and how.

Each file should have the name indicated...pay attention to the extensions.

Submission
Text Editor


Press Alt + F10 to access toolbar options
Word count: 0
