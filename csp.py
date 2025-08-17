class SudokuCSP:
    def __init__(self, board):
        self.board = board  # 9x9 Sudoku board
        self.size = 9  # Size of the Sudoku grid
        self.subgrid_size = 3  # Size of the subgrid (3x3)

    def is_valid(self, row, col, num):
        # Check if 'num' is not in the given row
        for j in range(self.size):
            if self.board[row][j] == num:
                return False

        # Check if 'num' is not in the given column
        for i in range(self.size):
            if self.board[i][col] == num:
                return False

        # Check if 'num' is not in the corresponding 3x3 subgrid
        start_row = row - row % self.subgrid_size
        start_col = col - col % self.subgrid_size
        for i in range(start_row, start_row + self.subgrid_size):
            for j in range(start_col, start_col + self.subgrid_size):
                if self.board[i][j] == num:
                    return False

        return True  # No conflicts

    def find_empty_location(self):
        # Find an empty location in the Sudoku board
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == 0:  # 0 represents an empty cell
                    return (i, j)
        return None  # No empty location found

    def solve(self):
        empty_loc = self.find_empty_location()
        if not empty_loc:
            return True  # Puzzle solved

        row, col = empty_loc
        for num in range(1, self.size + 1):  # Numbers 1-9
            if self.is_valid(row, col, num):
                self.board[row][col] = num  # Assign num to the cell

                if self.solve():  # Recur to see if this leads to a solution
                    return True

                self.board[row][col] = 0  # Reset (backtrack)

        return False  # Trigger backtracking

    def print_board(self):
        for row in self.board:
            print(" ".join(str(num) for num in row))


# Example Sudoku puzzle (0 represents empty cells)
sudoku_board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

if __name__ == "__main__":
    sudoku = SudokuCSP(sudoku_board)
    print("Original Sudoku Board:")
    sudoku.print_board()

    if sudoku.solve():
        print("\nSolved Sudoku Board:")
        sudoku.print_board()
    else:
        print("No solution exists.")
