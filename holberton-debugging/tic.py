#!/usr/bin/python3

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)


def check_winner(board, player):

    # rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_draw(board):
    for row in board:
        if " " in row:
            return False
    return True


def tic_tac_toe():

    board = [[" "] * 3 for _ in range(3)]
    player = "X"

    while True:

        print_board(board)

        try:
            row = int(input(f"Enter row (0-2) for player {player}: "))
            col = int(input(f"Enter column (0-2) for player {player}: "))

            if row < 0 or row > 2 or col < 0 or col > 2:
                print("Invalid coordinates!")
                continue

            if board[row][col] != " ":
                print("That spot is already taken!")
                continue

            board[row][col] = player

            if check_winner(board, player):
                print_board(board)
                print(f"Player {player} wins!")
                break

            if is_draw(board):
                print_board(board)
                print("It's a draw!")
                break

            player = "O" if player == "X" else "X"

        except ValueError:
            print("Please enter numbers only.")


tic_tac_toe()