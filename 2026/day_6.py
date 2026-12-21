from collections import defaultdict
import math

def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()

def prep_map(data):

    light_map = defaultdict(list)

    for row in data:
        r = row.split("-")
        primary = r[0]
        if "," in r[1]:
            links = r[1].split(",")
        else:
            links = [r[1]]
        light_map[primary] += links
        for l in links:
            light_map[l].append(primary)

    return light_map


def part_1(data):
    rt = math.sqrt(len(data.keys()))
    # given we start at 0 we can just get the middle value lazily
    middle = int(rt/2)

    # any corner will work
    pos = sorted(data, key=lambda k: len(data[k]))[0]
    used = []

    for i in range(middle):
    # for i in range(int(rt)-1):
        used.append(pos)
        new_moves = [nm for nm in data[pos] if nm not in used]
        used += new_moves
        moves = data[new_moves[0]] + data[new_moves[1]]
        pos = [m for m in moves if m != pos and moves.count(m) > 1][0]
        #1328 bad

    print(f"Part_1 total: {pos}")


def part_2(data):
    total = 0

    print(f"Part_2 total: {total}")


def main():
    test_data = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".split("\n")
    real_data = read_input().split("\n")
    data_list = [test_data, real_data]

    for data in data_list:
        prepped_data = prep_map(data)
        part_1(data=prepped_data)
        part_2(data=prepped_data)


if __name__ == '__main__':
    main()

