import sys


def import_puzzle(path: str) -> list[str]:
    with open(path, 'r') as f:
        return f.read().splitlines('\n')


def main(puzzle: list[str]) -> int:
    row_length = len(puzzle[0])
    count = 0
    for row_num, row in enumerate(puzzle[:-1]):
        found_tree = False
        # find first tree
        for i in range(row_length):
            if row[i] != '#':
                continue

            # find second tree
            for j in range(row_length - i - 1):
                real_col_coord = j + i + 1
                if row[real_col_coord] != '#':
                    continue
                
                # save upper tree coordinates
                left_col = i
                right_col = real_col_coord

                # find all lower rows with a tree at the same columns
                for tmp, next_row in enumerate(puzzle[row_num + 1:]):
                    if next_row[left_col] == '#' and next_row[right_col] == '#':
                        print(f'found tree at ({row_num},{left_col}) -> ({tmp + 1}, {right_col})')
                        count += 1
                        # found_tree = True
                        # break

                # if found_tree is True:
                #     break

            # if found_tree is True:
            #     break

    return count


if __name__ == '__main__':
    # if len(sys.argv) != 2:
    #     print(f'syntax: {sys.argv[0]} INPUT_PATH')
    # input_path = sys.argv[0]

    # puzzle = import_puzzle(input_path)
    puzzle = ['#####',
              '#####',
              '#####',
              '#####',
              '#####',]
    result = main(puzzle)

    print(f'Result is {result}')
    exit(0)