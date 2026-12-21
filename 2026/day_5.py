import re
import itertools

def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def prep_buttons(raw_buttons:str) -> list:

    return re.sub(r"[\[\]]", "", raw_buttons).split(" ")


def the_calculator(start_val:str, button:str) -> str:

    if start_val == "0":
        if re.match(r"\*|/|oct|bksp", button):
            return "0"
        else:
            return button[-1]

    if "*" in button:
        return str(int(start_val)*int(button[1]))
    if "/" in button:
        return str(int(int(start_val)/int(button[1])))
    if "->" in button:
        return re.sub(button[0], button[-1], start_val)
    if "oct" in button:
        return oct(int(start_val))[2:]
    if "bksp" in button:
        if len(start_val) == 1:
            return "0"
        return start_val[:len(start_val)-1]

    return start_val + button


def part_1(data):
    raw_nums = []

    button_combos = []

    for i in range(1, 4):
        button_combos += list(itertools.product(data, repeat=i))

    for bc in button_combos:
        val = "0"
        for b in bc:
            val = the_calculator(start_val=val, button=b)
        raw_nums.append(val)

    numbers = [int(n) for n in set(raw_nums)]

    print(f"Part_1 total: {sum(numbers)}")


def part_2(data):
    total = 0

    print(f"Part_2 total: {total}")


def main():
    test_data = prep_buttons("[9] [*9] [/2] [1->9] [oct] [bksp]")
    real_data = prep_buttons(read_input())
    data_list = [test_data, real_data]

    for data in data_list:
        part_1(data=data)
        part_2(data=data)


if __name__ == '__main__':
    main()

