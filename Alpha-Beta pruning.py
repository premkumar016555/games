import pygame
import sys

# Constants
WIDTH, HEIGHT = 400, 400
GRID_SIZE = 4
CELL_SIZE = WIDTH // GRID_SIZE
LINE_WIDTH = 5
CIRCLE_RADIUS = CELL_SIZE // 3
CROSS_WIDTH = 15
SPACE = CELL_SIZE // 4

# Colors
BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe (O-X) Game vs AI")
screen.fill(BG_COLOR)

# Create an empty board
board = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
player = 1  # Human player
ai_player = 2  # AI player

def draw_lines():
    # Draw the grid lines
    for i in range(1, GRID_SIZE):
        pygame.draw.line(screen, LINE_COLOR, (0, CELL_SIZE * i), (WIDTH, CELL_SIZE * i), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (CELL_SIZE * i, 0), (CELL_SIZE * i, HEIGHT), LINE_WIDTH)

def draw_figures():
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            if board[i][j] == 1:
                pygame.draw.line(screen, CROSS_COLOR, (j * CELL_SIZE + SPACE, i * CELL_SIZE + CELL_SIZE - SPACE),
                                 (j * CELL_SIZE + CELL_SIZE - SPACE, i * CELL_SIZE + SPACE), CROSS_WIDTH)
                pygame.draw.line(screen, CROSS_COLOR, (j * CELL_SIZE + SPACE, i * CELL_SIZE + SPACE),
                                 (j * CELL_SIZE + CELL_SIZE - SPACE, i * CELL_SIZE + CELL_SIZE - SPACE), CROSS_WIDTH)
            elif board[i][j] == 2:
                pygame.draw.circle(screen, CIRCLE_COLOR, (j * CELL_SIZE + CELL_SIZE // 2, i * CELL_SIZE + CELL_SIZE // 2), CIRCLE_RADIUS, CROSS_WIDTH)

def check_winner():
    # Check rows, columns, and diagonals for a winner
    for i in range(GRID_SIZE):
        if all(board[i][j] == player for j in range(GRID_SIZE)):
            return True
        if all(board[j][i] == player for j in range(GRID_SIZE)):
            return True
    if all(board[i][i] == player for i in range(GRID_SIZE)):
        return True
    if all(board[i][GRID_SIZE - 1 - i] == player for i in range(GRID_SIZE)):
        return True
    return False

def is_board_full():
    return all(cell != 0 for row in board for cell in row)

def reset_game():
    global board, player
    board = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    player = 1
    screen.fill(BG_COLOR)
    draw_lines()
    pygame.display.update()

def alpha_beta(board, depth, alpha, beta, is_maximizing):
    if check_winner():
        return -10 + depth  # AI wins
    if check_winner() == player:
        return 10 - depth  # Player wins
    if is_board_full():
        return 0  # Draw

    if is_maximizing:
        max_eval = -float('inf')
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if board[i][j] == 0:
                    board[i][j] = ai_player  # AI's move
                    eval = alpha_beta(board, depth + 1, alpha, beta, False)
                    board[i][j] = 0  # Undo the move
                    max_eval = max(max_eval, eval)
                    alpha = max(alpha, eval)
                    if beta <= alpha:
                        break
        return max_eval
    else:
        min_eval = float('inf')
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if board[i][j] == 0:
                    board[i][j] = player  # Player's move
                    eval = alpha_beta(board, depth + 1, alpha, beta, True)
                    board[i][j] = 0  # Undo the move
                    min_eval = min(min_eval, eval)
                    beta = min(beta, eval)
                    if beta <= alpha:
                        break
        return min_eval

def ai_move():
    best_value = -float('inf')
    best_move = (-1, -1)
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            if board[i][j] == 0:
                board[i][j] = ai_player
                move_value = alpha_beta(board, 0, -float('inf'), float('inf'), False)
                board[i][j] = 0
                if move_value > best_value:
                    best_value = move_value
                    best_move = (i, j)
    board[best_move[0]][best_move[1]] = ai_player  # Make the best move

# Draw the initial grid
draw_lines()

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouseX = event.pos[0]
            mouseY = event.pos[1]

            clicked_row = mouseY // CELL_SIZE
            clicked_col = mouseX // CELL_SIZE

            if board[clicked_row][clicked_col] == 0:
                board[clicked_row][clicked_col] = player
                if check_winner():
                    print(f"Player {player} wins!")
                    reset_game()
                elif is_board_full():
                    print("It's a draw!")
                    reset_game()
                else:
                    ai_move()
                    if check_winner():
                        print(f"AI {ai_player} wins!")
                        reset_game()
                    elif is_board_full():
                        print("It's a draw!")
                        reset_game()

            screen.fill(BG_COLOR)
            draw_lines()
            draw_figures()
            pygame.display.update()
