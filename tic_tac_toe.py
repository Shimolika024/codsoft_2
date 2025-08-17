import math
import random
# from datetime import datetime

# Constants
Ai = 'O'
Human = 'X'
blank = '-'

# Color codes
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Print board
def print_board(board):
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print('| ' + ' | '.join(color_cell(cell) for cell in row) + ' |')
    print()

# Color cells
def color_cell(cell):
    if cell == Human:
        return RED + cell + RESET
    elif cell == Ai:
        return GREEN + cell + RESET
    else:
        return cell

# Check winner
def check_winner(board, player):
    win_combi = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    return any(all(board[i] == player for i in combi) for combi in win_combi)

# Check if board is full
def is_board_full(board):
    return all(cell != blank for cell in board)

# Minimax with alpha-beta pruning
def minimax_alpha_beta(board, depth, alpha, beta, maximizing_player):
    if check_winner(board, Ai):
        return 10 - depth
    elif check_winner(board, Human):
        return depth - 10
    elif is_board_full(board):
        return 0

    if maximizing_player:
        max_eval = -math.inf
        for i in range(9):
            if board[i] == blank:
                board[i] = Ai
                eval_score = minimax_alpha_beta(board, depth + 1, alpha, beta, False)
                board[i] = blank
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
        return max_eval
    else:
        min_eval = math.inf
        for i in range(9):
            if board[i] == blank:
                board[i] = Human
                eval_score = minimax_alpha_beta(board, depth + 1, alpha, beta, True)
                board[i] = blank
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
        return min_eval

# Best move finder
def find_best_move(board, difficulty):
    if difficulty == "easy":
        # Random available move
        return random.choice([i for i in range(9) if board[i] == blank])
    elif difficulty == "medium":
        # 50% chance random, 50% best move
        if random.random() < 0.5:
            return random.choice([i for i in range(9) if board[i] == blank])
    # Perfect AI
    best_move = -1
    best_eval = -math.inf
    for i in range(9):
        if board[i] == blank:
            board[i] = Ai
            eval_score = minimax_alpha_beta(board, 0, -math.inf, math.inf, False)
            board[i] = blank
            if eval_score > best_eval:
                best_eval = eval_score
                best_move = i
    return best_move

# Game loop
def play_game():
    scoreboard = {"Human": 0, "AI": 0, "Draws": 0}
    board1 = [str(i) for i in range(9)]

    difficulty = input("Choose difficulty (easy / medium / hard): ").strip().lower()
    if difficulty not in ["easy", "medium", "hard"]:
        difficulty = "hard"

    while True:
        board2 = [blank] * 9
        print("\n" + CYAN + "Initial Board (index positions):" + RESET)
        print_board(board1)

        first = input("Do you want to play first? (y/n): ").lower()
        if first == "n":
            ai_move = find_best_move(board2, difficulty)
            board2[ai_move] = Ai

        while True:
            print(CYAN + "Current Board:" + RESET)
            print_board(board2)

            # Player move
            try:
                move = int(input("Select your move (0-8): "))
                if move < 0 or move > 8:
                    print("Invalid range! Enter a number from 0 to 8.")
                    continue
            except ValueError:
                print("Please enter a valid number.")
                continue

            if board2[move] == blank:
                board2[move] = Human
            else:
                print("Cell already taken! Try again.")
                continue

            if check_winner(board2, Human):
                print_board(board2)
                print(RED + "Human wins!" + RESET)
                scoreboard["Human"] += 1
                break
            elif is_board_full(board2):
                print_board(board2)
                print(YELLOW + "It's a draw!" + RESET)
                scoreboard["Draws"] += 1
                break

            # AI move
            ai_move = find_best_move(board2, difficulty)
            board2[ai_move] = Ai

            if check_winner(board2, Ai):
                print_board(board2)
                print(GREEN + "AI wins!" + RESET)
                scoreboard["AI"] += 1
                break
            elif is_board_full(board2):
                print_board(board2)
                print(YELLOW + "It's a draw!" + RESET)
                scoreboard["Draws"] += 1
                break

        print(CYAN + f"Scoreboard: Human {scoreboard['Human']} | AI {scoreboard['AI']} | Draws {scoreboard['Draws']}" + RESET)
        again = input("Play again? (y/n): ").lower()
        if again != 'y':
            break

if __name__ == "__main__":
    play_game()
