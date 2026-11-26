def is_safe(board, row, column):
    for previous_row in range(row):
        if board[previous_row][column] == "Q":
            return False

    check_row = row-1
    check_column = column-1

    while check_row >= 0 and check_column >= 0:
        if board[check_row][check_column] == "Q":
            return False
        check_row -= 1
        check_column -= 1

    check_row = row-1
    check_column = column+1

    while check_row >= 0 and check_column <len(board):
        if board[check_row][check_column] == "Q":
            return False
        check_row -= 1
        check_column += 1

    return True

solutions = []

def solve_n_queen(board, row):
    if row == len(board):
        solution = [line.copy() for line in board]
        solutions.append(solution)
        return

    for column in range(len(board)):
        if is_safe(board, row, column):
            board[row][column] = "Q"
            solve_n_queen(board, row+1)
            board[row][column] = "."

board = [
    [".", ".", ".", "."],
    [".", ".", ".", "."],
    [".", ".", ".", "."],
    [".", ".", ".", "."]
]

solve_n_queen(board, 0)

print("Number of solutions:", len(solutions))

for solution in solutions:
    for line in solution:
        print(line)
    print()