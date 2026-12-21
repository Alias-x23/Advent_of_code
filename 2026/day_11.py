import operator
import numpy as np
import itertools

def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def part_1(data):
    total = 2026

    op_dict = {
        ">": operator.gt,
        "<": operator.lt,
        "+": operator.add,
        "-": operator.sub,
    }

    for line in data:
        if "if" in line:
            condition = line.split("if acc ")[1].split(" ")
            if not op_dict[condition[0]](total, int(condition[1])):
                continue
            line = line.split(" if")[0]
        if "acc = acc" in line:
            total += int(line.split("+ ")[1])
        else:
            total = int(line.split(" ")[2]) - total


    print(f"Part_1 total: {total}")


def part_2(data):
    path = np.array([2026])

    op_dict = {
        ">": operator.gt,
        "<": operator.lt,
    }

    data.reverse()

    for line in data:
        potential_paths = np.array([])
        dead_paths = []
        # for i, p in enumerate(path):
        if "if" in line:
            line_start = line.split(" if")[0]

            # a condition can add a new path if the existing number would skip it and the operation after would result in the skipped number
            # e.g. x + 8 if x < 7          if the number is 10 then both 2 and 10 satisfy this conditions rule or skip and 2 is the new path

            if "acc = acc" in line_start:
                # new_p = p - int(line_start.split("+ ")[1])
                # potential_paths = [p - int(line_start.split("+ ")[1]) for p in path]
                potential_paths = path - int(line_start.split("+ ")[1])
            else:
                # new_p = int(line_start.split(" ")[2]) - p
                potential_paths = np.array([int(line_start.split(" ")[2]) - p for p in path])

            condition = line.split("if acc ")[1].split(" ")
            # if op_dict[condition[0]](new_p, int(condition[1])):
            #     potential_paths.append(new_p)

            # potential_paths = [p for p in potential_paths if op_dict[condition[0]](p, int(condition[1]))]
            if condition[0] == ">":
                potential_paths = potential_paths[potential_paths > int(condition[1])]
                dead_paths = path[path > int(condition[1])]
            else:
                potential_paths = potential_paths[potential_paths < int(condition[1])]
                dead_paths = path[path < int(condition[1])]

            # if op_dict[condition[0]](p, int(condition[1])):
            #     dead_paths.append(p)
            # dead_paths = [p for p in path if op_dict[condition[0]](p, int(condition[1]))]

        else:
            if "acc = acc" in line:
                # path[i] -= int(line.split("+ ")[1])
                # path = [p - int(line.split("+ ")[1]) for p in path]
                path = path - int(line.split("+ ")[1])
            else:
                # path[i] = int(line.split(" ")[2]) - p
                path = np.array([int(line.split(" ")[2]) - p for p in path])

        # if potential_paths.size > 0:
        path = np.concatenate((path, potential_paths))
        # path += potential_paths
        # dead_paths = [dp for dp in dead_paths if dp not in potential_paths]
        dead_paths = list(set(dead_paths) - set(potential_paths))
        # path = [pa for pa in path if pa not in dead_paths]
        path = list(set(path) - set(dead_paths))
        path = list(set(path))
        path = np.array(path)

    print(f"Part_2 total: {len(path)}")


def part_2_range_old(data):
    # based on a hint this version is attempting to use ranges instead of unique values
    # this should stop the list/array from becoming to large to process
    # paths = np.array([(2026, 2026)])
    paths = [(2026, 2026)]
    data.reverse()

    op_dict = {
        ">": operator.gt,
        "<": operator.lt,
    }

    for line in data:
        potential_paths = []
        dead_paths = []
        for p_ranges in paths:
            path_range = [r for r in range(p_ranges[0], p_ranges[1]+1)]
            if "if" in line:
                line_start = line.split(" if")[0]

                if "acc = acc" in line_start:
                    # potential_paths = path_range - int(line_start.split("+ ")[1])
                    # potential_paths.append(path_range - int(line_start.split("+ ")[1]))
                    potential_paths += [p - int(line_start.split("+ ")[1]) for p in path_range]
                else:
                    # potential_paths = np.array([int(line_start.split(" ")[2]) - p for p in path])
                    # potential_paths.append(np.array([int(line_start.split(" ")[2]) - p for p in path_range]))
                    potential_paths += [int(line_start.split(" ")[2]) - p for p in path_range]

                condition = line.split("if acc ")[1].split(" ")

                potential_paths += [p for p in potential_paths if op_dict[condition[0]](p, int(condition[1]))]
                dead_paths = [p for p in path_range if op_dict[condition[0]](p, int(condition[1]))]

                # if condition[0] == ">":
                #     # potential_paths = potential_paths[potential_paths > int(condition[1])]
                #     # dead_paths = path_range[path_range > int(condition[1])]
                #     potential_paths.append(potential_paths[potential_paths > int(condition[1])])
                #     dead_paths.append(path_range[path_range > int(condition[1])])
                # else:
                #     # potential_paths = potential_paths[potential_paths < int(condition[1])]
                #     # dead_paths = path_range[path_range < int(condition[1])]
                #     potential_paths.append(potential_paths[potential_paths < int(condition[1])])
                #     dead_paths.append(path_range[path_range < int(condition[1])])

            else:
                if "acc = acc" in line:
                    # path_r = path_r - int(line.split("+ ")[1])
                    potential_paths.append(path_range - int(line.split("+ ")[1]))
                else:
                    # path_r = np.array([int(line.split(" ")[2]) - p for p in path_r])
                    potential_paths.append(np.array([int(line.split(" ")[2]) - p for p in path_range]))

        full_potentials = np.concatenate(potential_paths)
        full_dead = np.concatenate(dead_paths)
        full_dead = list(set(full_dead) - set(full_potentials))

        raw_paths = np.concatenate((paths, full_potentials))
        raw_paths = list(set(raw_paths) - set(full_dead))


        # this has come one level further out so will need redoing
        # path = np.concatenate((path, potential_paths))
        # dead_paths = list(set(dead_paths) - set(potential_paths))
        # path = list(set(path) - set(dead_paths))
        path = list(set(path))
        path = np.array(path)

    # this will need to take into account the ranges as well
    print(f"Part_2 total: {len(path)}")



def part_2_range(data):
    paths = [(2026, 2026)]

    op_dict = {
        ">": operator.gt,
        "<": operator.lt,
    }

    data.reverse()

    for line in data:
        new_ranges = []
        for p_ranges in paths:
            if "if" in line:
                line_start = line.split(" if")[0]

                if "acc = acc" in line:
                    potential_range = (p_ranges[0] - int(line_start.split("+ ")[1]), p_ranges[1] - int(line_start.split("+ ")[1]))
                else:
                    potential_range = (int(line_start.split(" ")[2]) - p_ranges[0], int(line_start.split(" ")[2]) - p_ranges[1])

                condition = line.split("if acc ")[1].split(" ")
                condition_val = int(condition[1])

                #logic for the new potential range
                if op_dict[condition[0]](potential_range[0], condition_val) and op_dict[condition[0]](potential_range[1], condition_val):
                    new_ranges += [potential_range]
                elif not op_dict[condition[0]](potential_range[0], condition_val) and not op_dict[condition[0]](potential_range[1], condition_val):
                    pass
                else:
                    if condition[0] == ">":
                        new_ranges += [(condition_val, potential_range[1])]
                    else:
                        new_ranges += [(potential_range[0], condition_val)]

                # logic for the original range
                if not op_dict[condition[0]](p_ranges[0], condition_val) and not op_dict[condition[0]](p_ranges[0], condition_val):
                    new_ranges += [p_ranges]
                elif op_dict[condition[0]](p_ranges[0], condition_val) and op_dict[condition[0]](p_ranges[0], condition_val):
                    pass
                else:
                    if condition[0] == ">":
                        new_ranges += [(p_ranges[0], condition_val)]
                    else:
                        new_ranges += [(condition_val, p_ranges[1])]

            # i can probably remove the if "if" split
            else:
                if "acc = acc" in line:
                    # potential_paths = [p - int(line.split("+ ")[1]) for p in path_range]
                    new_ranges += [(p_ranges[0] - int(line.split("+ ")[1]), p_ranges[1] - int(line.split("+ ")[1]))]
                else:
                    # potential_paths = [int(line.split(" ")[2]) - p for p in path_range]
                    new_ranges += [(int(line.split(" ")[2]) - p_ranges[0], int(line.split(" ")[2]) - p_ranges[1])]

        # need to sort overlapping ranges
        # paths = new_ranges
        range_starts = [n[0] for n in new_ranges]
        range_ends = [n[1] for n in new_ranges]
        raw_vals = range_starts + range_ends
        raw_vals = list(set(raw_vals))
        paths = [r for r in ranges(raw_vals)]

    # range_starts = [p[0] for p in paths]
    # range_ends = [p[1] for p in paths]
    # raw_vals = range_starts + range_ends
    # raw_vals = list(set(raw_vals))
    # paths = [r for r in ranges(raw_vals)]

    total = sum([len(range(p[0], p[1]+1)) for p in paths])

    print(f"Part_2 total: {total}")



def ranges(i):
    # a function from the internet which groups a list of ints into a list of tuples of (min_val, max_val)
    for a, b in itertools.groupby(enumerate(i), lambda pair: pair[1] - pair[0]):
        b = list(b)
        yield b[0][1], b[-1][1]




def main():
    test_data = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359""".split("\n")
    real_data = read_input().split("\n")
    data_list = [test_data, real_data]

    for data in data_list:
        part_1(data=data)
        # part_2(data=data)
        part_2_range(data=data)


if __name__ == '__main__':
    main()

