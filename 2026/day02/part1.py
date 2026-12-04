import sys


def import_program(path: str) -> str:
    with open(path, 'r') as f:
        return f.read().rstrip()


def main(program: str) -> int:
    value_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    steps = [value_map[x] for x in program]

    position = 0
    for step in steps:
        # The problem is just modular arithmetic. We know how many spaces from
        # our current spot to the next letter in the pattern by taking 
        # (position % 6) and then find the distance between, taking that result
        # mod 6 to coerce result to be positive. For the same letter back to back
        # i.e. jump == 0, we convert to jump = 6.
        jump = (step - (position % 6)) % 6
        if jump == 0:
            jump = 6
        position += jump

    return position


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'syntax: {sys.argv[1]} INPUT_PATH')
        exit(1)
    input_path = sys.argv[1]

    program = import_program(input_path)
    # program = 'vvvvvv'
    result = main(program)

    print(f'Result is {result}')
    exit(0)
