import tkinter as tk
import random

# Function to check for a winner
def check_winner(board, player):
    win_conditions = [
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],
        [board[2][0], board[1][1], board[0][2]],
    ]
    return [player, player, player] in win_conditions

# Function to check for a tie
def check_tie(board):
    for row in board:
        if " " in row:
            return False
    return True

# Minimax algorithm
def minimax(board, depth, is_maximizing):
    if check_winner(board, "O"):
        return 1
    if check_winner(board, "X"):
        return -1
    if check_tie(board):
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i][j] = " "
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i][j] = " "
                    best_score = min(score, best_score)
        return best_score

# Function for the AI move
def ai_move(board):
    best_score = -float("inf")
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, 0, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)
    if move:
        board[move[0]][move[1]] = "O"

# Function for player move
def player_move(row, col):
    global board
    if board[row][col] == " ":
        board[row][col] = "X"
        buttons[row][col].config(text="X")
        if check_winner(board, "X"):
            result_label.config(text="Player wins!")
            disable_buttons()
        elif check_tie(board):
            result_label.config(text="It's a tie!")
        else:
            ai_move(board)
            update_buttons()
            if check_winner(board, "O"):
                result_label.config(text="AI wins!")
                disable_buttons()
            elif check_tie(board):
                result_label.config(text="It's a tie!")

# Function to update button texts after AI move
def update_buttons():
    for i in range(3):
        for j in range(3):
            if board[i][j] != " ":
                buttons[i][j].config(text=board[i][j])

# Function to disable buttons after game ends
def disable_buttons():
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(state="disabled")

# Create the main window
root = tk.Tk()
root.title("Tic-Tac-Toe")

# Initialize the board
board = [[" " for _ in range(3)] for _ in range(3)]
buttons = []

# Create buttons for the Tic-Tac-Toe board
for i in range(3):
    row_buttons = []
    for j in range(3):
        button = tk.Button(root, text=" ", font=('Arial', 40), width=5, height=2,
                           command=lambda row=i, col=j: player_move(row, col))
        button.grid(row=i, column=j)
        row_buttons.append(button)
    buttons.append(row_buttons)

# Label to show the game result
result_label = tk.Label(root, text="", font=('Arial', 20))
result_label.grid(row=3, column=0, columnspan=3)

root.mainloop()
