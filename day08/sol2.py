import sys
from collections import defaultdict
from itertools import combinations
from math import dist


def parent(roots, i):
    if roots[i] == i:
        return i
    roots[i] = parent(roots, roots[i])
    return roots[i]


def join(roots, i, j):
    if parent(roots, j) < parent(roots, i):
        join(roots, j, i)
    roots[parent(roots, j)] = parent(roots, i)


def to_trip(line):
    return tuple(map(int, line.split(",")))


def get_part_one(roots):
    root_dict = defaultdict(int)
    for i in range(len(roots)):
        root_dict[parent(roots, i)] += 1
    sizes = sorted(root_dict.values())
    return sizes[-3] * sizes[-2] * sizes[-1]


def main(x: str):
    with open(f"{x}.txt", "r") as in_file:
        lines = in_file.read().splitlines()
    coords = list(map(to_trip, lines))
    cd = dict()
    for i, coord in enumerate(coords):
        cd[coord] = i
    roots = [i for i in range(len(coords))]
    edges = sorted(combinations(coords, 2), key=lambda a: dist(a[0], a[1]))
    added = 0
    i = 0
    while added < len(coords) - 1:
        s, d = edges[i]
        si = cd[s]
        di = cd[d]
        if parent(roots, si) != parent(roots, di):
            join(roots, si, di)
            added += 1
        if i == (999 if x == "1" else 9):
            part_one = get_part_one(roots)
        i += 1
    part_two = s[0] * d[0]
    print(part_one)
    print(part_two)


if __name__ == "__main__":
    main(sys.argv[1])
