import sys


def import_data(path: str) -> list[str]:
    with open(path, 'r') as f:
        return f.read().splitlines()


def compute_minimum_instruction(barcode: str) -> int:
    barcode_length = len(barcode)
    # for all possible lengths of instructions (less than barcode length as that is always valid)
    for i in range(1, barcode_length):
        # for all jumps of i starting at all spots less than i
        for j in range(i):
            # if the number of unique characters not '?' is 1 then we've found a solultion
            if len({c for c in barcode[j::i] if c != '?'}) > 1:
                break
        else:
            return i

    return barcode_length


def main(barcodes: list[str]) -> int:
    count = 0
    for barcode in barcodes:
        count += compute_minimum_instruction(barcode)

    return count


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'syntax: {sys.argv[0]} INPUT_PATH')
        exit(1)
    input_path = sys.argv[1]

    barcodes = import_data(input_path)
    result = main(barcodes)

    print(f'Result is {result}')
    exit(0)
