from io import SEEK_END, StringIO
import sys


def import_program(path: str) -> str:
    with open(path, 'r') as f:
        return f.read().rstrip()


def part1_main(program: str) -> int:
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


def find_waypoint_counts(program: str) -> dict[str, int]:
    return {
        'r': program.count('r'),
        'o': program.count('o'),
        'y': program.count('y'),
        'g': program.count('g'),
        'b': program.count('b'),
        'v': program.count('v'),
    }


def get_next_optimal_waypoint(current: str, counts: dict[str, int]):
    """Finds and returns the optimally distanced next waypoint
    depending on the remaining count of waypoints. This function 
    DOES NOT decrement the computed value in `counts`, and the calling
    function must do this.
    """

    value_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    order = 'roygbv'

    # We should only need to search 6 values, and a while loop may infinite loop
    target = 6
    for _ in range(6):
        # Just some index/map manipulation to find which waypoint is `target`
        # spaces ahead of `current` as a str character.
        value = order[(value_map[current] + target) % 6]
        if counts[value] < 1:
            target -= 1
            continue

        return value

    raise Exception('We shouldn\'t have gotten here [get_next_optimal_waypoint()]')


def find_length_from_start(starting_waypoint: str, program: str) -> int:
    """Finds the program for the longest distance traveled when starting
    at a specific waypoint.
    """

    current_waypoint = starting_waypoint
    counts = find_waypoint_counts(program)
    longest_program = StringIO()

    for _ in range(len(program)):
        next_waypoint = get_next_optimal_waypoint(current_waypoint, counts)
        counts[next_waypoint] -= 1
        longest_program.write(next_waypoint)
        current_waypoint = next_waypoint

    optimal_program = longest_program.getvalue()

    return part1_main(optimal_program)


def main(program: str) -> int:
    # We are allowed to start from any waypoint. Therefore compute the optimal
    # lengths from starting at all six possible waypoints and take the longest.

    waypoints = 'roygbv'
    lengths = [find_length_from_start(w, program) for w in waypoints]

    return max(lengths)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'syntax: {sys.argv[1]} INPUT_PATH')
        exit(1)
    input_path = sys.argv[1]

    program = import_program(input_path)
    result = main(program)

    print(f'Result is {result}')
    exit(0)
