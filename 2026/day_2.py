from typing import Dict


def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()

def gen_move_dict()-> Dict[str,int]:
    order_string = "roygbv"

    move_keys = [x+y for x in order_string for y in order_string]

    steps = [6, 1, 2, 3, 4, 5]
    full_steps = [6, 1, 2, 3, 4, 5]

    for i in range(1, 6):
        full_steps += steps[-i:] + steps[:6 - i]

    # move_dict = {k: v for k, v in (move_keys, full_steps)}
    move_dict = dict(zip(move_keys, full_steps))

    return move_dict


def part_1(data, move_dict):
    total = 0

    # first position must always be r
    data = "r" + data

    steps = [move_dict[f"{data[i]}{data[i+1]}"] for i in range(len(data)-1)]

    # for i in range(len(data) - 1):
    #     x = f"{data[i]}{data[i+1]}"

    print(f"Part_1 total: {sum(steps)}")


def part_2(data, move_dict):
    # first position must always be r
    data = "r" + data

    # to have the greatest move each time we should just have to order them based on the highest as each runs off
    # which is essentially just the plan backwards from the starting letter
    custom_order = ["r", "v", "b", "g", "y", "o"]

    sorted_data = sorted(data, key=lambda step: [custom_order.index(s) for s in step])

    steps = [move_dict[f"{sorted_data[i]}{sorted_data[i + 1]}"] for i in range(len(sorted_data) - 1)]

    print(f"Part_2 total: {sum(steps)}")


def main():
    test_data = "roygbvroygbvroygbv"
    real_data = read_input()
    data_list = [test_data, real_data]

    move_dict = gen_move_dict()

    for data in data_list:
        part_1(data=data, move_dict=move_dict)
        part_2(data=data, move_dict=move_dict)


if __name__ == '__main__':
    main()

