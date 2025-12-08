import sys
from functools import reduce


def parse_line(line: str) -> tuple[int, int]:
    r1, r2 = line.split("-")
    return (int(r1), int(r2))


def main(i: str):
    with open(f"{i}.txt", "r") as in_file:
        segment1, segment2 = in_file.read().split("\n\n")
        ranges = sorted(map(parse_line, segment1.splitlines()))
        queries = sorted(map(int, segment2.splitlines()))

    merged_ranges = []
    start, end = ranges[0]
    for nxt in ranges[1:]:
        if nxt[0] - end > 1:
            merged_ranges.append((start, end))
            start, end = nxt
        else:
            end = max(end, nxt[1])
    merged_ranges.append((start, end))

    print(merged_ranges)
    cur_i = 0
    cur_j = 0
    part_one = 0
    while cur_i < len(merged_ranges) and cur_j < len(queries):
        cur_s, cur_e = merged_ranges[cur_i]
        cur_query = queries[cur_j]
        if cur_query < cur_s:
            cur_j += 1
            continue
        if cur_query <= cur_e:
            part_one += 1
            cur_j += 1
            continue
        cur_i += 1

    part_two = reduce(
        lambda acc, merged_range: acc + merged_range[1] - merged_range[0] + 1,
        merged_ranges,
        0,
    )
    print(part_two)


if __name__ == "__main__":
    main(sys.argv[1])
