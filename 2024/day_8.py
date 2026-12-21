from collections import defaultdict
import numpy as np


def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def part_1(coord_dict, data):
    anti_nodes = []

    for cords in coord_dict.values():
        temp_nodes = []
        for i, pos in enumerate(cords):
            dist_list = [tuple(np.subtract(pos, next_pos)) for next_pos in cords if next_pos != pos]
            temp_nodes += [tuple(np.add(pos, dist)) for dist in dist_list]


        temp_nodes = list(set(temp_nodes))
        good_nodes = [node for node in temp_nodes if (0 <= node[0] <= len(data)-1) and (0 <= node[1] <= len(data[0])-1)]
        anti_nodes += good_nodes

    anti_nodes = sorted(list(set(anti_nodes)))

    print(f"Part_1 total: {len(anti_nodes)}")


def part_2(coord_dict, data):
    anti_nodes = []

    for cords in coord_dict.values():
        if len(cords) == 1:
            # if only one node exists we can skip it
            continue
        temp_nodes = []
        for i, pos in enumerate(cords):
            dist_list = [tuple(np.subtract(pos, next_pos)) for next_pos in cords if next_pos != pos]

            # add additional distances to the edge of the map
            # include the starting nodes themselves if they have at least one line (dist)

            extended_dists = []
            for dist in dist_list:
                extended_dists += [tuple(np.multiply(dist, n)) for n in range(1, len(data))]

            temp_nodes += [tuple(np.add(pos, dist)) for dist in extended_dists]
            temp_nodes.append(pos)

        temp_nodes = list(set(temp_nodes))
        good_nodes = [node for node in temp_nodes if
                      (0 <= node[0] <= len(data) - 1) and (0 <= node[1] <= len(data[0]) - 1)]
        anti_nodes += good_nodes

    anti_nodes = sorted(list(set(anti_nodes)))

    print(f"Part_2 total: {len(anti_nodes)}")


def get_coord_dict(data):

    coord_dict = defaultdict(lambda: [])

    for i, row in enumerate(data):
        for j, col in enumerate(row):
            if col == ".":
                continue
            coord_dict[col].append((i,j))

    return coord_dict


def main():
    data = read_input()
    data = data.split("\n")

    coord_dict = get_coord_dict(data)

    part_1(coord_dict, data)
    part_2(coord_dict, data)


if __name__ == '__main__':
    main()


# 323 too high
