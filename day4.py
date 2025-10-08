# Direction as (row, col)
DIRECTIONS = [
    (0,1), (-1,1), (-1,0), (-1, -1), (0, -1), (1, -1), (1,0), (1,1)
]

def load_input():
    """
    Load the puzzle input and return as a list of rows
    """
    with open('input.txt', 'r') as file:
        input_puzzle = file.read().splitlines()
    return input_puzzle

def in_bounds(row, col, dir_row, dir_col, word_len, row_len, col_len):
    """
    Check if the word fits in the grid starting from (i, j) in direction (dir_row, dir_col)
    """
    end_row = row + dir_row * (word_len - 1)
    end_col = col + dir_col * (word_len - 1)
    return 0 <= end_row < row_len and 0 <= end_col < col_len

def match_word(row, col, dir_row, dir_col, word, puzzle):
    """
    Check if the word matches the puzzle starting at (i, j) in direction (dir_row, dir_col).
    """
    for i in range(len(word)):
        new_row = row + dir_row * i
        new_col = col + dir_col * i
        if puzzle[new_row][new_col] != word[i]:
            return False
    return True

def is_valid_triplet(triplet):
    """
    Check is the triplet is "MAS" or "SAM"
    """
    return triplet == ['M', 'A', 'S'] or triplet == ['S', 'A', 'M']


def is_valid_diagonal(start_row, start_col, dir_row, dir_col, puzzle, row_len, col_len):
    """
    Check if the diagonal starting at (start_row, start_col) in direction (dir_row, dir_col)
    forms either 'MAS' or 'SAM'.
    """
    if not in_bounds(start_row, start_col, dir_row, dir_col, 3, row_len, col_len):
        return False

    letters = [
        puzzle[start_row + dir_row * i][start_col + dir_col * i] for i in range(3)
    ]

    return is_valid_triplet(letters)

def part1(puzzle, word):
    """
    Count all occurrences of the word in the puzzle in all 8 directions.
    """
    row_len = len(puzzle)
    col_len = len(puzzle[0])
    word_len = len(word)
    count = 0

    for row in range(row_len):
        for col in range(col_len):
            if puzzle[row][col] != word[0]:
                continue
            for dir_row, dir_col in DIRECTIONS:
                if in_bounds(row, col, dir_row, dir_col, word_len, row_len, col_len):
                    if match_word(row, col, dir_row, dir_col, word, puzzle):
                        count += 1
    return count

def part2(puzzle):
    """
    Count the number of X-MAS patterns in the puzzle.
    """
    row_len = len(puzzle)
    col_len = len(puzzle[0])
    count = 0

    for row in range(1, row_len - 1):
        for col in range(1, col_len - 1):
            start1 = (row - 1, col - 1)
            start2 = (row - 1, col + 1)

            if is_valid_diagonal(*start1, 1, 1, puzzle, row_len, col_len) and \
               is_valid_diagonal(*start2, 1, -1, puzzle, row_len, col_len):
                count += 1
    return count

if __name__ == '__main__':
    puzzle = load_input()
    part1_word = 'XMAS'
    part1_count = part1(puzzle, part1_word)
    print(f"Part1 Total Count: {part1_count}")

    part2_count = part2(puzzle)
    print(f"Part2 Total Count: {part2_count}")    
