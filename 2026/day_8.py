def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def part_1(data):
    seed = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1])
    size = int(data[2].split(": ")[1])

    pos = 0

    while True:
        new_chars = pos*2 + 1
        if len(seed) >= start + size:
            break
        # x = seed[pos:new_chars]
        seed += seed[pos:new_chars][::-1]
        pos += 1

    # -1 for python starting at zero shenaniganry
    print(f"Part_1 total: {seed[start-1:start+size-1]}")


def part_2(data):
    seed = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1]) + 100000000000000
    size = int(data[2].split(": ")[1])

    pos = 0

    while True:
        new_chars = pos * 2 + 1
        if len(seed) >= start + size:
            break
        # x = seed[pos:new_chars]
        seed += seed[pos:new_chars][::-1]
        pos += 1

    # -1 for python starting at zero shenaniganry
    print(f"Part_1 total: {seed[start - 1:start + size - 1]}")


def main():
    test_data = """Seed: abcde
Password start: 60
Password length: 8""".split("\n")
    real_data = read_input().split("\n")
    data_list = [test_data, real_data]

    for data in data_list:
        part_1(data=data)
        part_2(data=data)


if __name__ == '__main__':
    main()

