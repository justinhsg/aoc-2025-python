import sys
from heapq import *
from collections import defaultdict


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


def e_dist(a, b):
    return sum([(a[i] - b[i]) ** 2 for i in range(3)])


def main(x: str):
    with open(f"{x}.txt", "r") as in_file:
        lines = in_file.read().splitlines()
    coords = list(map(to_trip, lines))
    roots = [i for i in range(len(coords))]
    heap = []

    for i in range(len(coords)):
        for j in range(i + 1, len(coords)):
            c_i = coords[i]
            c_j = coords[j]
            dist = e_dist(c_i, c_j)
            if len(heap) < (1000 if x == "1" else 10):
                heappush(heap, (-dist, i, j))
            else:
                if -heap[0][0] > dist:
                    heappushpop(heap, (-dist, i, j))
    for edge in heap:
        join(roots, edge[1], edge[2])
    root_dict = defaultdict(int)
    for i in range(len(roots)):
        root_dict[parent(roots, i)] += 1
    sizes = sorted(root_dict.values())

    print(sizes[-1] * sizes[-2] * sizes[-3])

    added = set([0])
    frontier = [(e_dist(coords[0], coords[j]), 0, j) for j in range(1, len(coords))]
    heapify(frontier)
    for i in range(len(coords) - 1):
        while frontier[0][1] in added and frontier[0][2] in added:
            heappop(frontier)
        _, ni, nj = heappop(frontier)
        to_add = ni if ni not in added else nj
        added.add(to_add)
        for k in range(len(coords)):
            if k not in added:
                heappush(frontier, (e_dist(coords[to_add], coords[k]), to_add, k))
    print(coords[ni][0] * coords[nj][0])


if __name__ == "__main__":
    main(sys.argv[1])
