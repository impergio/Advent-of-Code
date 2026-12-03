def get_num_squares(grid: list[str]) -> int:
    num_squares = 0
    for i, row in enumerate(grid):
        for j in range(len(row)):
            if grid[i][j] == '#':
                num_squares += get_valid_squares(grid, i, j)
    return num_squares

def get_valid_squares(grid: list[str], row: int, col: int) -> int:
    # top left square is grid[row, col]
    # top right square is grid[row, col + steps]
    # bottom left square is grid[row + steps, col]
    # bottom right square is grid[row + steps, col + steps]
    
    square_count = 0
    grid_width = len(grid[row])
    steps = 1
    for i in range(col + 1, grid_width):
        if grid[row][i] == '#': # Top right
            if (row + steps < len(grid) and
                grid[row + steps][col] == '#' and grid[row + steps][col + steps] == '#'): # Bottom left and bottom right
                    square_count += 1
        steps += 1

    return square_count

if __name__ == '__main__':
    grid = []
    with open('input.txt', 'r') as file:
        for line in file:
            row = line.replace("\n", "")
            grid.append(row)

    print("Number of squares:", get_num_squares(grid))