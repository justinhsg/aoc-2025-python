import sys

def main(i: str):
    with open(f"{i}.txt", 'r') as in_file:        
        lines:list[str] = in_file.read().splitlines()
    cur = 50
    part_one = 0
    part_two = 0
    for line in lines:
        diff = int(line[1:])
        dir = -1 if line[0] == 'L' else 1
        prev_cur = cur
        part_two += diff // 100
        if dir < 0:
            cur -= (diff%100)
        else:
            cur += diff%100
        if cur < 0:
            part_two += 1 if prev_cur != 0 else 0
        if cur == 0 or cur == 100:
            part_two += 1 if prev_cur != 0 else 0
            part_one += 1
        if cur > 100:
            part_two += 1
        cur %= 100
    print(part_one)
    print(part_two)

if __name__ == "__main__":
    main(sys.argv[1])