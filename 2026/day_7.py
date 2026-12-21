import numpy as np

def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def prep_data(data):

    global path_dict

    global g_data

    g_data = data

    path_dict = {k[0]: k[1] for k in [d.split(" is ") for d in data]}

    # added for part 2
    # for d in data:
    #     if "from" in d:
    #         line_check = d.split(" from ")
    #         if line_check[1] not in path_dict:
    #             original_key = line_check[0].split(" is ")[0]
    #             other_ref = [d2 for d2 in data if f"{original_key} " in d2]

                # original_data = line_check[0].split(" is ")
                # reversed_distance = [int(o) for o in original_data[1].split(",")]
                # path_dict[line_check[1]] = f"-{reversed_distance[0]},-{reversed_distance[1]} from {original_data[0]}"

    return


def recursive_locator(val):

    if "at" in val:
        val = val.replace("at ", "")
        val = val.split(",")
        return np.array([int(val[0]), int(val[1])])
    if "between" in val:
        val = val.replace("between ", "")
        val = val.replace("and ", "")
        val = val.split(" ")
        return (recursive_locator(path_dict[val[0]]) + recursive_locator(path_dict[val[1]]))/2
    if "from" in val:
        val = val.replace("from ", "")
        val = val.split(" ")
        return recursive_locator(path_dict[val[1]]) + np.array([int(x) for x in val[0].split(",")])

    return val


def recursive_locator_part_2(key, previous_key):
    if key not in path_dict.keys():
        reversed_ref = [d for d in g_data if f" {key}" in d and previous_key not in d][0]
        if "from" in reversed_ref:
            12


    val = path_dict[key]

    if "at" in val:
        val = val.replace("at ", "")
        val = val.split(",")
        return np.array([int(val[0]), int(val[1])])
    if "between" in val:
        val = val.replace("between ", "")
        val = val.replace("and ", "")
        val = val.split(" ")
        return (recursive_locator_part_2(val[0], key) + recursive_locator_part_2(val[1], key))/2
    if "from" in val:
        val = val.replace("from ", "")
        val = val.split(" ")
        return recursive_locator_part_2(val[1], key) + np.array([int(x) for x in val[0].split(",")])

    return val


def part_1():
    # prep_data(data)

    loc = recursive_locator(path_dict["SHOVEL"])

    print(f"Part_1 location: {loc}")


def part_2():
    # prep_data(data)

    if "X" not in path_dict.keys():
        print("test data does not have an x?")
        return

    loc = recursive_locator_part_2("X", "")

    print(f"Part_2 location: {loc}")


def main():
    test_data = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".split("\n")
    real_data = read_input().split("\n")
    prep_data(real_data)
    data_list = [test_data, real_data]

    for data in data_list:
        prep_data(data)
        part_1()
        part_2()


if __name__ == '__main__':
    main()

