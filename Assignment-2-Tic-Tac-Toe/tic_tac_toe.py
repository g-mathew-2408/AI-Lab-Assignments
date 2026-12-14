
import math

def print_board(board):
    print()
    for i in range(3):
        print(" | ".join(board[i * 3:i * 3 + 3]))
        if i < 2:
            print("--+---+--")
    print()


def check_winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None


def minimax(board, is_maximizing):
    winner = check_winner(board)

    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if " " not in board:
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False)
                board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True)
                board[i] = " "
                best_score = min(score, best_score)

        return best_score


def computer_move(board):
    best_score = -math.inf
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = "O"


def play_game():
    board = [" "] * 9

    print("TIC TAC TOE")
    print("You are X | Computer is O")

    while True:
        print_board(board)

        try:
            move = int(input("Enter position (1-9): ")) - 1
        except ValueError:
            print("Enter a valid number.")
            continue

        if move < 0 or move > 8 or board[move] != " ":
            print("Invalid move. Try again.")
            continue

        board[move] = "X"

        if check_winner(board) == "X":
            print_board(board)
            print("You win!")
            break

        if " " not in board:
            print_board(board)
            print("It's a draw!")
            break

        computer_move(board)

        if check_winner(board) == "O":
            print_board(board)
            print("Computer wins!")
            break

        if " " not in board:
            print_board(board)
            print("It's a draw!")
            break


play_game()
