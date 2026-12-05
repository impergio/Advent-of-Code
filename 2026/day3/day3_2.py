def get_num_squares(grid: list[str]) -> int:
    num_squares = 0

    for i, row in enumerate(grid):
        for j in range(len(row)):
            if grid[i][j] == '#':
                num_squares += get_valid_squares(grid, i, j)

    return num_squares

def get_valid_squares(grid: list[str], row: int, col: int) -> int:
    square_count = 0
    grid_height = len(grid)
    grid_width = len(grid[row])
    # top left square is grid[row, col]
    # top right square is grid[row + row_steps, col + coL_steps]
    # bottom left square is grid[row + col_steps][col - row_steps]
    # bottom right square is grid[row + row_steps + col_steps][col + col_steps - row_steps]
    
    row_steps = 0
    col_steps = 1
    for i in range(row, grid_height):
        for j in range(col + 1, grid_width):
            if grid[i][j] == '#': # Top right
                if (row + col_steps < grid_height and row + row_steps + col_steps < grid_height and
                    col + col_steps - row_steps >= 0 and
                    grid[row + col_steps][col - row_steps] == '#' and # Bottom left
                    grid[row + row_steps + col_steps][col + col_steps - row_steps] == '#'): # Bottom right
                        square_count += 1

            col_steps += 1
        col_steps = 1
        row_steps += 1

    return square_count

if __name__ == '__main__':
    grid = []
    with open('input.txt', 'r') as file:
        for line in file:
            row = line.replace("\n", "")
            grid.append(row)

    print("Number of squares:", get_num_squares(grid))