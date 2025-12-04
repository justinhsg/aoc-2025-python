import sys
import os
def main(i: str):
    with open(f"{i}.txt", 'r') as in_file:        
        grid:list[list[str]] = [ list(line) for line in in_file.read().splitlines()]
    part_one = 0
    w, h = len(grid[0]), len(grid)
    adjs = [[0 for _ in row] for row in grid]
    dc = [-1,0,1,-1,1,-1,0,1]
    dr = [-1,-1,-1,0,0,1,1,1]
    
    cur_gen = set()
    alls = set()
    part_two_set = set()
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if col != '@':
                continue
            alls.add((r,c))
            count = 0
            for d in range(8):
                nr = r+dr[d]
                nc = c+dc[d]
                if( 0 <= nr < h and 0 <= nc < w):
                    if grid[nr][nc] == '@':
                        count+=1
                        adjs[nr][nc] += 1
                        
            if count < 4:
                cur_gen.add((r,c))
                part_two_set.add((r,c))
                part_one += 1
                
                
    
    
    
    part_one = len(cur_gen)
    while(cur_gen):
        next_gen = set()
        for (r,c) in cur_gen:
            for d in range(8):
                nr = r+dr[d]
                nc = c+dc[d]
                if (nr,nc) in alls:
                    adjs[nr][nc] -= 1
                    if adjs[nr][nc] < 4 and (nr, nc) not in part_two_set:
                        next_gen.add((nr,nc))    
                        part_two_set.add((nr,nc))
        cur_gen = next_gen
    
    part_two = len(part_two_set)
    print(part_one)
    print(part_two)
                
            

if __name__ == "__main__":
    main(sys.argv[1])