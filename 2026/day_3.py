import numpy as np

def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def part_1(data):
    total = 0

    # cord = tuple(zip(*np.where(data == "#")))
    raw_cords = np.where(data == "#")
    cord_list = [(raw_cords[0][i], raw_cords[1][i]) for i in range(len(raw_cords[0]))]

    # for _ in cord_list:
    while True:
        c = cord_list.pop(0)
        if c[0] == len(data) - 1:
            break
        matching_x_cords = [x for x in cord_list if x[0] == c[0]]
        for mx in matching_x_cords:
            # vectors = np.subtract(mx, c)
            x_vector = np.subtract(mx, c)[1]
            z = [(c[0]+x_vector, c[1]), (c[0]+x_vector, c[1]+x_vector)]
            if (c[0]+x_vector, c[1]) in cord_list and (c[0]+x_vector, c[1]+x_vector) in cord_list:
                total += 1

    print(f"Part_1 total: {total}")

    return total


def part_2(data, p1_total):
    total = 0

    raw_cords = np.where(data == "#")
    cord_list = [(raw_cords[0][i], raw_cords[1][i]) for i in range(len(raw_cords[0]))]

    while True:
        c = cord_list.pop(0)
        # no need to check points at the bottom and left border
        if c[0] == len(data) - 1:
            break
        if c[1] == 0:
            continue
        # the potential can be limited to below and right of the first point, this means we know the direction
        # the other possible points have to be from these existing 2
        potential_cords = [x for x in cord_list if x[0] > c[0] and x[1] > c[1]]
        for pc in potential_cords:
            vectors = np.subtract(pc, c)
            # bl = (c[0]+vectors[1], c[1]-vectors[0])
            # br = (pc[0]+vectors[1], pc[1]-vectors[0])
            if (c[0]+vectors[1], c[1]-vectors[0]) in cord_list and (pc[0]+vectors[1], pc[1]-vectors[0]) in cord_list:
                total += 1


    print(f"Part_2 total: {total}")
    print(f"Total total: {total + p1_total}")


def main():
    test_data = """#.###
.##.#
##.##
.#.#.
.##.#""".split("\n")
    test_data = np.array([[t for t in td] for td in test_data])
    real_data = np.array([[d for d in rd] for rd in read_input().split("\n")])
    data_list = [test_data, real_data]

    for data in data_list:
        p1_total = part_1(data=data)
        part_2(data=data, p1_total=p1_total)


if __name__ == '__main__':
    main()

