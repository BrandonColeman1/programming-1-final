
# Question 3 – 3x3 Number Slide Puzzle
# AI Disclosure: I used AI assistance to understand Python concepts and help write this code.

import random


class SlidePuzzle:
    def __init__(self):
        self.board = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, "_"]
        ]

    def print_board(self):
        for row in self.board:
            print(" ".join(str(number) for number in row))
        print()

    def slide(self, direction):
        moves = {
            "w": (-1, 0),
            "a": (0, -1),
            "s": (1, 0),
            "d": (0, 1)
        }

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
                    else:
                        print("Invalid move!")

                    return

    def scramble(self, moves):
        directions = ["w", "a", "s", "d"]

        for _ in range(moves):
            direction = random.choice(directions)
            self.slide(direction)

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

    while not puzzle.is_solved():
        puzzle.print_board()

        direction = input("Move (w/a/s/d) or quit: ").lower()

        if direction == "quit":
            print("Thanks for playing!")
            break

        if direction not in ["w", "a", "s", "d"]:
            print("Invalid input. Please use w, a, s, d, or quit.")
            continue

        puzzle.slide(direction)

    if puzzle.is_solved():
        puzzle.print_board()
        print("Congratulations! You solved the puzzle!")


main()
