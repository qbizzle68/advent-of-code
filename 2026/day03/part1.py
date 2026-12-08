import sys


def import_puzzle(path: str) -> list[str]:
    with open(path, 'r') as f:
        return f.read().splitlines('\n')


def main(puzzle: list[str]) -> int:
    row_length = len(puzzle[0])
    num_rows = len(puzzle)
    count = 0

    for row_num, row in enumerate(puzzle[:-1]):
        # find first tree
        for i in range(row_length - 1):
            if row[i] != '#':
                continue

            # find next tree while accounting for the largest possible square
            rows_remaining = num_rows - row_num - 1
            stop = min(rows_remaining + i + 1, row_length)
            for j in range(i + 1, stop):
                if row[j] != '#':
                    continue

                # check the coordinates j rows ahead for the square
                distance = j - i
                square_row = puzzle[row_num + distance]
                if square_row[i] == '#' and square_row[j] == '#':
                    count += 1

    return count


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'syntax: {sys.argv[0]} INPUT_PATH')
    input_path = sys.argv[1]

    puzzle = import_puzzle(input_path)
    result = main(puzzle)

    print(f'Result is {result}')
    exit(0)