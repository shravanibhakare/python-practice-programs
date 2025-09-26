import random

def generate_grid(size):
    """Generate a random Sudoku grid with some cells empty (marked as 0)."""
    grid = [[random.randint(1, size) for _ in range(size)] for _ in range(size)]
    
    # Remove 1/3 of the numbers to leave empty spaces
    empty_cells = (size * size) // 3  
    for _ in range(empty_cells):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        grid[i][j] = 0  # Empty cell

    return grid

def print_grid(grid):
    """Display the Sudoku grid, using '_' for empty spaces."""
    for row in grid:
        print(" ".join(f"{num if num != 0 else '_':2}" for num in row))
    print()  # Extra newline for better readability

def is_valid_move(grid, size, row, col, num):
    """Check if placing 'num' at (row, col) is valid."""
    if num < 1 or num > size:
        print(f"Number must be between 1 and {size}.")
        return False
    if grid[row][col] != 0:
        print("This cell is already filled! Choose another.")
        return False
    return True

def is_grid_filled(grid):
    """Check if the grid is completely filled."""
    for row in grid:
        if 0 in row:
            return False
    return True

def main():
    print("Welcome to the Sudoku Game!")
    size_input = input("Enter grid size (4 for 4x4, 9 for 9x9). Press Enter for default 9x9: ").strip()
    size = 9 if size_input == "" else int(size_input)

    if size not in [4, 9, 16]:
        print("Invalid size! Defaulting to 9x9.")
        size = 9

    grid = generate_grid(size)
    
    print("Here is your Sudoku grid:")
    print_grid(grid)

    while not is_grid_filled(grid):
        print("Enter your move (row, col, number) separated by spaces (e.g., '1 2 3'):")
        move = input().strip().split()

        if len(move) != 3:
            print("Invalid input! Please enter exactly three numbers.")
            continue

        row, col, num = int(move[0]) - 1, int(move[1]) - 1, int(move[2])

        if 0 <= row < size and 0 <= col < size and is_valid_move(grid, size, row, col, num):
            grid[row][col] = num
            print("Updated Sudoku grid:")
            print_grid(grid)
        else:
            print("Invalid move! Try again.")

    print("Congratulations! You completed the grid.")

if __name__ == "__main__":
    main()

