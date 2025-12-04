import sys
import os
def main(i: str):
    with open(f"{i}.txt", 'r') as in_file:        
        grids:list[list[int]] = [ list(map(int, line)) for line in in_file.read().splitlines()]
    part_one = 0
    part_two = 0
    for grid in grids:
        best = [grid[i] for i in range(len(grid)-12, len(grid))]
        for i in range(len(grid)-13, -1, -1):
            cur = grid[i]
            if cur >= best[0]:
                t = best[0]
                for j in range(1, 12):
                    if t >= best[j]:
                        ti = best[j]
                        best[j] = t
                        t = ti
                    else:
                        break
                best[0] = cur
        part_two += sum([best[i] * (10 ** (11-i)) for i in range(12)])
        best_t = grid[len(grid)-2]
        best_o = grid[len(grid)-1]
        for i in range(len(grid)-3, -1, -1):
            cur = grid[i]
            if cur >= best_t:
                best_o = max(best_o, best_t)
                best_t = cur
        part_one += (best_t * 10 + best_o)
    print(part_one)
    print(part_two)
                
            

if __name__ == "__main__":
    main(sys.argv[1])