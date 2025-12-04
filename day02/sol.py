import sys


def add_invalids(start, end, p1_invalids: set[int], p2_invalids:set[int]):
    start_str = str(start)
    end_str = str(end)
    n_digits = len(start_str)
    half_len = len(start_str) // 2
    for i in range(1, half_len+1):
        if n_digits % i != 0:
            continue
        to_repeat = int(start_str[:i])
        to_end = int(end_str[:i])
        n_repeats = n_digits // i
        for query in range(to_repeat, to_end+1):
            to_check = int(str(query) * n_repeats)
            
            if(start <= to_check <= end):
                p2_invalids.add(to_check)
                if(n_repeats == 2):
                    p1_invalids.add(to_check)
    
                

def main(i: str):
    with open(f"{i}.txt", 'r') as in_file:        
        ranges:list[str] = in_file.read().split(",")
    part_one = 0
    part_two = 0
    p1_invalids = set()
    p2_invalids = set()
    for r in ranges:
        raw_s, raw_e = r.split("-")
        
        for n_digits in range(len(raw_s), len(raw_e)+1):
            start = max( 10 ** (n_digits-1), int(raw_s))
            end = min(int(raw_e), 10 ** n_digits - 1)
            add_invalids(start, end, p1_invalids, p2_invalids)
    part_one = sum(p1_invalids)
    part_two = sum(p2_invalids)
    print(part_one)
    print(part_two)

if __name__ == "__main__":
    main(sys.argv[1])