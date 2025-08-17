import heapq

# Define the Node class to store the state of each grid cell
class Node:
    def __init__(self, position, parent=None):
        self.position = position  # The (x, y) position on the grid
        self.parent = parent  # Parent node, used to backtrack the path
        self.g = 0  # Cost from start to current node
        self.h = 0  # Heuristic cost from current node to the goal
        self.f = 0  # Total cost (g + h)

    def __eq__(self, other):
        return self.position == other.position

    def __lt__(self, other):
        return self.f < other.f

# Define a heuristic function (Manhattan distance)
def heuristic(node_position, goal_position):
    return abs(node_position[0] - goal_position[0]) + abs(node_position[1] - goal_position[1])

# A* Search Algorithm with step-by-step output
def astar_search(grid, start, goal):
    start_node = Node(start)
    goal_node = Node(goal)

    open_list = []
    closed_list = set()

    heapq.heappush(open_list, start_node)

    while open_list:
        current_node = heapq.heappop(open_list)
        closed_list.add(current_node.position)

        # Print current node and lists
        print(f"Current Node: {current_node.position}, g: {current_node.g}, h: {current_node.h}, f: {current_node.f}")
        print(f"Open List: {[node.position for node in open_list]}")
        print(f"Closed List: {closed_list}\n")

        # If the goal is reached, return the path
        if current_node.position == goal_node.position:
            path = []
            while current_node:
                path.append(current_node.position)
                current_node = current_node.parent
            return path[::-1]  # Return reversed path

        # Generate child nodes
        (x, y) = current_node.position
        neighbors = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

        for next in neighbors:
            if (0 <= next[0] < len(grid)) and (0 <= next[1] < len(grid[0])) and grid[next[0]][next[1]] == 0:
                neighbor_node = Node(next, current_node)

                if neighbor_node.position in closed_list:
                    continue

                neighbor_node.g = current_node.g + 1
                neighbor_node.h = heuristic(neighbor_node.position, goal_node.position)
                neighbor_node.f = neighbor_node.g + neighbor_node.h

                # Check if the neighbor is already in the open list
                if add_to_open(open_list, neighbor_node):
                    heapq.heappush(open_list, neighbor_node)

    return None  # No path found

# Check if we should add the node to the open list
def add_to_open(open_list, neighbor_node):
    for node in open_list:
        if neighbor_node == node and neighbor_node.g >= node.g:
            return False
    return True

# Function to display the grid
def display_grid(grid, path=None):
    grid_display = [['#' if cell == 1 else '.' for cell in row] for row in grid]
    if path:
        for (x, y) in path:
            grid_display[x][y] = 'O'  # Mark the path
    for row in grid_display:
        print(' '.join(row))
    print()

# Main game function
def main():
    # Define the grid (0 = free, 1 = obstacle)
    grid = [
        [0, 0, 0, 1, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0]
    ]

    start = (0, 0)  # Starting position
    goal = (4, 4)   # Goal position

    print("Initial Grid:")
    display_grid(grid)

    path = astar_search(grid, start, goal)
    
    if path:
        print("Path found:")
        print(path)
        display_grid(grid, path)
    else:
        print("No path found.")

if __name__ == "__main__":
    main()
