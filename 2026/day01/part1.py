from collections import defaultdict
import sys

def import_data(path: str) -> list[int]:
    with open(path, 'r') as f:
        raw_data = f.read()

    data = map(lambda o: int(o), raw_data.split('\n'))

    return data

def main(data: list[int]) -> int:
    count = defaultdict(int)

    for d in data:
        count[d] += 1

    sorted_values = sorted(count.items(), key=lambda o: o[1], reverse=True)

    return sorted_values[0][0] * sorted_values[1][0] * sorted_values[2][0]


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'syntax: {sys.argv[0]} INPUT_PATH')
    input_path = sys.argv[1]
    data = import_data(input_path)
    result = main(data)
    print(f'Result is {result}')

    exit(0)
