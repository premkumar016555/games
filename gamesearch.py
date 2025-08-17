def check_winner(board, player):
    # Check rows and columns
    for i in range(4):  # Check for 4x4 board
        if all(board[i][j] == player for j in range(4)) or all(board[j][i] == player for j in range(4)):
            return True
    # Check diagonals
    if all(board[i][i] == player for i in range(4)) or all(board[i][3 - i] == player for i in range(4)):
        return True
    return False

def is_board_full(board):
    # Check if any cell is still 0 (empty)
    return all(cell != 0 for row in board for cell in row)

def alpha_beta(board, depth, alpha, beta, is_maximizing, player, opponent):
    print(f"\nDepth: {depth}, Alpha: {alpha}, Beta: {beta}, Maximizing: {is_maximizing}")
    for row in board:
        print(row)

    if check_winner(board, player):
        print(f"Player {player} wins! Returning score: {10 - depth}")
        return 10 - depth, None  # Maximizing player wins
    elif check_winner(board, opponent):
        print(f"Player {opponent} wins! Returning score: {depth - 10}")
        return depth - 10, None  # Minimizing player wins
    elif is_board_full(board):
        print("Board is full! Returning score: 0")
        return 0, None  # Draw

    best_move = None  # To store the best move

    if is_maximizing:
        max_eval = -float('inf')
        for i in range(4):  # Check for 4x4 board
            for j in range(4):  # Check for 4x4 board
                if board[i][j] == 0:  # Check for empty cell
                    board[i][j] = player  # Simulate the move
                    eval, _ = alpha_beta(board, depth + 1, alpha, beta, False, player, opponent)
                    board[i][j] = 0  # Undo the move
                    if eval > max_eval:
                        max_eval = eval
                        best_move = (i, j)
                    alpha = max(alpha, eval)
                    print(f"Maximizing: Updated max_eval: {max_eval}, Best move: {best_move}, Alpha: {alpha}, Beta: {beta}")
                    if beta <= alpha:
                        print("Pruning branches, Beta <= Alpha")
                        break
        return max_eval, best_move
    else:
        min_eval = float('inf')
        for i in range(4):  # Check for 4x4 board
            for j in range(4):  # Check for 4x4 board
                if board[i][j] == 0:  # Check for empty cell
                    board[i][j] = opponent  # Simulate the move
                    eval, _ = alpha_beta(board, depth + 1, alpha, beta, True, player, opponent)
                    board[i][j] = 0  # Undo the move
                    if eval < min_eval:
                        min_eval = eval
                        best_move = (i, j)
                    beta = min(beta, eval)
                    print(f"Minimizing: Updated min_eval: {min_eval}, Best move: {best_move}, Alpha: {alpha}, Beta: {beta}")
                    if beta <= alpha:
                        print("Pruning branches, Beta <= Alpha")
                        break
        return min_eval, best_move

# Example board configuration for a 4x4 game
board = [
    [1, 2, 0, 0],  # 'X' = 1, 'O' = 2, 0 = empty
    [0, 1, 2, 0],
    [2, 1, 0, 0],
    [0, 0, 0, 0]
]
player = 1  # 'X'
opponent = 2  # 'O'

# Calculate optimal score and best move
score, best_move = alpha_beta(board, 0, -float('inf'), float('inf'), True, player, opponent)
print(f"\nOptimal score for player {player} with Alpha-Beta Pruning: {score}")
print(f"Best move for player {player}: {best_move}")
