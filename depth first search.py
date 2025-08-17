# Define the game map (grid)
game_map = [
    ['S', ' ', ' ', '#', ' ', ' ', ' '],
    ['#', '#', ' ', '#', ' ', '#', ' '],
    [' ', ' ', ' ', ' ', ' ', '#', ' '],
    [' ', '#', '#', '#', ' ', '#', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', 'G']
]

# Directions for moving in the grid (up, down, left, right)
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# Function to check if the next move is valid
def is_valid(x, y, visited, game_map):
    rows, cols = len(game_map), len(game_map[0])
    # Check if within bounds, not visited, and not an obstacle
    return 0 <= x < rows and 0 <= y < cols and game_map[x][y] != '#' and not visited[x][y]

# DFS function with step-by-step output
def dfs(x, y, visited, game_map, path):
    # Mark the current position as visited
    visited[x][y] = True
    path.append((x, y))  # Add the current position to the path

    # Print the current state of the game map with the path
    print_game_map(game_map, path)

    # If we found the goal 'G', return True
    if game_map[x][y] == 'G':
        return True
    
    # Explore all four directions
    for direction in directions:
        new_x, new_y = x + direction[0], y + direction[1]
        
        if is_valid(new_x, new_y, visited, game_map):
            # If DFS finds a path, return True
            if dfs(new_x, new_y, visited, game_map, path):
                return True

    # Backtrack: remove the current position from the path
    path.pop()
    return False

# Function to print the game map with the current path
def print_game_map(game_map, path):
    # Create a copy of the game map to display the current state
    display_map = [row.copy() for row in game_map]
    for (x, y) in path:
        display_map[x][y] = '.'  # Mark the path with '.'

    # Print the game map
    for row in display_map:
        print(' '.join(row))
    print()  # Newline for better readability

# Starting point (S)
def find_start(game_map):
    for i in range(len(game_map)):
        for j in range(len(game_map[0])):
            if game_map[i][j] == 'S':
                return i, j
    return None

# Main function to run DFS
def play_game_with_dfs(game_map):
    start = find_start(game_map)
    if start is None:
        print("Start point not found!")
        return False

    # Create a visited array
    visited = [[False for _ in range(len(game_map[0]))] for _ in range(len(game_map))]
    path = []  # To keep track of the path taken

    # Run DFS from the start position
    if dfs(start[0], start[1], visited, game_map, path):
        print("Goal found! Final Path:", path)
    else:
        print("No path to the goal.")

# Run the game
play_game_with_dfs(game_map)
