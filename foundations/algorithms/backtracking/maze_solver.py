def is_valid(maze, row, column):
    if row < 0 or row >= len(maze):
        return False

    if column < 0 or column >= len(maze[0]):
        return False

    if maze[row][column] == "#":
        return False

    return True

def solve_maze(maze, row, column, path, visited):

    if is_valid(maze, row, column) == False:
        return False
    if (row, column) in visited:
        return False

    visited.add((row, column))
    path.append((row, column))

    if maze[row][column] == "E":
        return True

    directions = [
        (-1, 0),  # Up
        (1, 0),  # Down
        (0, -1),  # Left
        (0, 1)  # Right
    ]

    for direction in directions:
        new_row = row + direction[0]
        new_column = column + direction[1]
        if solve_maze(maze, new_row, new_column, path, visited):
            return True

    path.pop()
    return False




maze = [
    ["S", ".", "#", "."],
    [".", ".", "#", "."],
    ["#", ".", ".", "."],
    ["#", "#", ".", "E"]
]

path = []
visited = set()

found = solve_maze(maze, 0, 0, path, visited)

print("Exit found:", found)
print("Path:", path)