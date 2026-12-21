import pandas as pd

def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def part_1(data, ascending=False, part=1):

    df = pd.DataFrame({"id": data})
    df = df.groupby("id", as_index=False).size()
    df = df.sort_values(by=["size"], ascending=ascending)

    top_3 = df[:3].prod()["id"]

    print(f"Part_{part} total: {top_3}")


def part_2(data):
    part_1(data=data, ascending=True, part=2)


def main():
    test_data = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
    real_data = [int(x) for x in read_input().split("\n")]
    data_list = [test_data, real_data]

    for data in data_list:
        part_1(data)
        part_2(data)


if __name__ == '__main__':
    main()

