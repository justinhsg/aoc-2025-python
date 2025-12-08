import sys
from functools import reduce


def parse_line(line: str) -> list:
    return line.split()


def main(i: str):
    with open(f"{i}.txt", "r") as in_file:
        lines = in_file.read().splitlines()
    ops = lines[-1].split()
    args = [list(map(int, line.split())) for line in lines[:-1]]
    n_args = len(lines) - 1
    part_one = 0
    for i, op in enumerate(ops):
        start = args[0][i]
        for argi in range(1, n_args):
            if op == "*":
                start *= args[argi][i]
            else:
                start += args[argi][i]
        part_one += start

    ops_line = lines[-1]
    i = len(ops_line) - 1
    args = []
    part_two = 0
    while i >= 0:
        args.append(int("".join([line[i] for line in lines[:-1]])))
        if ops_line[i] != " ":
            eval = (
                reduce(lambda a, b: a * b, args)
                if ops_line[i] == "*"
                else reduce(lambda a, b: a + b, args)
            )
            part_two += eval
            args.clear()
            i -= 1
        i -= 1

    print(part_one)
    print(part_two)


if __name__ == "__main__":
    main(sys.argv[1])
