def print_sudoku(grid):
    """Prints the sudoku board with . for -1."""
    for row in grid:
        print(" ".join("." if x == -1 else str(x) for x in row))


def is_valid(grid, row, col, num):
    """Check if num can be placed at grid[row][col]."""
    # Row and column check
    for i in range(9):
        if grid[row][i] == num or grid[i][col] == num:
            return False

    # 3x3 subgrid check
    start_row, start_col = (row // 3) * 3, (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if grid[i][j] == num:
                return False
    return True


def solve_sudoku(grid):
    """Solve sudoku using backtracking."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == -1:  # Empty cell
                for num in range(1, 10):
                    if is_valid(grid, row, col, num):
                        grid[row][col] = num
                        if solve_sudoku(grid):
                            return True
                        grid[row][col] = -1  # Backtrack
                return False
    return True


if __name__ == "__main__":
    print("Enter Sudoku (9 rows, 9 numbers each, use -1 for empty):")
    grid = [list(map(int, input().split())) for _ in range(9)]

    print("\nFor Input -1:")
    print_sudoku(grid)

    if solve_sudoku(grid):
        print("\nSolved Sudoku:")
        print_sudoku(grid)
    else:
        print("No solution exists!")
