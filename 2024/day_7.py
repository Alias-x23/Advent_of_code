def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def part_1(target_list, value_list):
    total = 0

    def recursive_operator_solver(current, target, values):
        """
        recursively try combinations of operators until a valid solution is found
        :param current: the running value
        :param target: the target value to reach
        :param values: a list of values to either add or multiply by
        """
        if not values:
            if current == target:
                return 1
            return 0

        for op in ["+", "*"]:
            if op == "+":
                new_current = current + values[0]
                if recursive_operator_solver(new_current, target, values[1:]):
                    return 1
            else:
                new_current = current * values[0]
                if recursive_operator_solver(new_current, target, values[1:]):
                    return 1


    for i in range(len(target_list)):
        starting_val = value_list[i][0]
        next_values = value_list[i][1:]
        check = recursive_operator_solver(starting_val, target_list[i], next_values)
        if check:
            total += target_list[i]

    print(f"Part_1 total: {total}")


def part_2(target_list, value_list):
    total = 0

    def recursive_operator_solver(current, target, values):
        """
        recursively try combinations of operators until a valid solution is found
        :param current: the running value
        :param target: the target value to reach
        :param values: a list of values to either add or multiply by
        """
        if not values:
            if current == target:
                return 1
            return 0

        for op in ["+", "*", "||"]:
            if op == "+":
                new_current = current + values[0]
                if recursive_operator_solver(new_current, target, values[1:]):
                    return 1
            if op == "*":
                new_current = current * values[0]
                if recursive_operator_solver(new_current, target, values[1:]):
                    return 1
            if op == "||":
                new_current = int(str(current) + str(values[0]))
                if recursive_operator_solver(new_current, target, values[1:]):
                    return 1


    for i in range(len(target_list)):
        starting_val = value_list[i][0]
        next_values = value_list[i][1:]
        check = recursive_operator_solver(starting_val, target_list[i], next_values)
        if check:
            total += target_list[i]

    print(f"Part_2 total: {total}")


def main():
    data = read_input()

    data_list = [d.split(" ") for d in data.split("\n")]

    target_list = [int(d[0][:-1]) for d in data_list]
    raw_values = [d[1:] for d in data_list]
    value_list = []

    for vl in raw_values:
        value_list.append([int(v) for v in vl])

    part_1(target_list, value_list)
    part_2(target_list, value_list)


if __name__ == '__main__':
    main()

