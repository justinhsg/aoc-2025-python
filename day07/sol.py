import sys
from collections import defaultdict


def main(i: str):
    with open(f"{i}.txt", "r") as in_file:
        lines = in_file.read().splitlines()
    cur_pos = defaultdict(int)
    next_pos = defaultdict(int)
    for i in range(len(lines[0])):
        if lines[0][i] == "S":
            cur_pos[i] += 1
            break
    part_one = 0
    for i in range(2, len(lines), 2):
        for pos in cur_pos:
            if lines[i][pos] == "^":
                next_pos[pos - 1] += cur_pos[pos]
                next_pos[pos + 1] += cur_pos[pos]
                part_one += 1
            else:
                next_pos[pos] += cur_pos[pos]
        cur_pos = next_pos
        next_pos = defaultdict(int)
    print(part_one)
    part_two = sum(cur_pos.values())

    print(part_two)


if __name__ == "__main__":
    main(sys.argv[1])
