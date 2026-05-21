#!/usr/bin/python3

import random
import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


class Minesweeper:

    def __init__(self, width=10, height=10, mines=10):
        self.width = width
        self.height = height

        # Generate random mine positions
        self.mines = set(random.sample(range(width * height), mines))

        # Game board
        self.field = [[' ' for _ in range(width)] for _ in range(height)]

        # Track revealed cells
        self.revealed = [
            [False for _ in range(width)]
            for _ in range(height)
        ]

    def print_board(self, reveal=False):

        clear_screen()

        print('  ' + ' '.join(str(i) for i in range(self.width)))

        for y in range(self.height):

            print(y, end=' ')

            for x in range(self.width):

                if reveal or self.revealed[y][x]:

                    # Show mines
                    if (y * self.width + x) in self.mines:
                        print('*', end=' ')

                    else:
                        count = self.count_mines_nearby(x, y)

                        if count > 0:
                            print(count, end=' ')
                        else:
                            print(' ', end=' ')

                else:
                    print('.', end=' ')

            print()

    def count_mines_nearby(self, x, y):

        count = 0

        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:

                # Skip current cell
                if dx == 0 and dy == 0:
                    continue

                nx = x + dx
                ny = y + dy

                if 0 <= nx < self.width and 0 <= ny < self.height:

                    if (ny * self.width + nx) in self.mines:
                        count += 1

        return count

    def reveal(self, x, y):

        # Out of bounds check
        if not (0 <= x < self.width and 0 <= y < self.height):
            return True

        # Already revealed
        if self.revealed[y][x]:
            return True

        # Hit a mine
        if (y * self.width + x) in self.mines:
            return False

        # Reveal cell
        self.revealed[y][x] = True

        # Auto reveal nearby cells if no nearby mines
        if self.count_mines_nearby(x, y) == 0:

            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:

                    nx = x + dx
                    ny = y + dy

                    if (
                        0 <= nx < self.width
                        and 0 <= ny < self.height
                        and not self.revealed[ny][nx]
                    ):
                        self.reveal(nx, ny)

        return True

    def check_win(self):

        for y in range(self.height):
            for x in range(self.width):

                # If non-mine cell is still hidden -> not win yet
                if (
                    (y * self.width + x) not in self.mines
                    and not self.revealed[y][x]
                ):
                    return False

        return True

    def play(self):

        while True:

            self.print_board()

            try:

                x = int(input("Enter x coordinate: "))
                y = int(input("Enter y coordinate: "))

                # Validate coordinates
                if not (0 <= x < self.width and 0 <= y < self.height):
                    print("Invalid coordinates!")
                    input("Press Enter to continue...")
                    continue

                # Reveal selected cell
                if not self.reveal(x, y):

                    self.print_board(reveal=True)

                    print("Game Over! You hit a mine.")
                    break

                # Win check
                if self.check_win():

                    self.print_board(reveal=True)

                    print("Congratulations! You've won the game.")
                    break

            except ValueError:

                print("Invalid input. Please enter numbers only.")
                input("Press Enter to continue...")


if __name__ == "__main__":

    game = Minesweeper()

    game.play()