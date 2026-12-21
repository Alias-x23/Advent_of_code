from copy import copy


def read_input():
    file_name = __file__
    day = file_name.split("day_")[1].split(".py")[0]
    t = open(f"inputs/day{day}.txt")
    return t.read()


def part_1(blocks_data, space_data):
    file_blocks = copy(blocks_data)
    spaces = copy(space_data)
    max_id = len(file_blocks) - 1
    out_list = []
    last_id_list = []

    for i, block in enumerate(file_blocks):
        out_list += [i for _ in range(int(block))]
        if i == len(file_blocks)-1:
            break
            # prevents potentially duplicating the last value
        space_size = int(spaces.pop(0))
        if space_size == 0:
            continue
        while space_size > len(last_id_list):
            next_highest_block = file_blocks.pop(-1)
            last_id_list += [max_id for _ in range(int(next_highest_block))]
            max_id -= 1

        out_list += last_id_list[:space_size]
        last_id_list = last_id_list[space_size:]

    # add the remainder after the last loop
    out_list += last_id_list

    total = sum([v*j for v, j in enumerate(out_list)])

    print(f"Part_1 total: {total}")


def part_2(blocks_data, space_data):
    file_blocks = [int(b) for b in blocks_data]
    spaces = [int(s) for s in space_data]

    out_list = [[i for _ in range(block)] for i, block in enumerate(file_blocks)]
    reversed_blocks = list(reversed(out_list))

    s = 0
    for n in range(1, len(spaces)*2, 2):
        out_list.insert(n, ["." for _ in range(spaces[s])])
        s += 1

    for j, block in enumerate(reversed_blocks):
        # need to make sure code exits at right point
        if j == len(reversed_blocks) - 1:
            break
        # ~~~~~~~~~~~~~~~~~~~~~~
        available_spaces = [space for space in spaces if space >= len(block)]
        if not available_spaces:
            continue
        space_index = spaces.index(available_spaces[0])
        # spaces.insert(space_index, 0)
        space_pos = ["." for _ in range(spaces[space_index])]
        replace_index = out_list.index(space_pos)
        spaces[space_index] = available_spaces[0] - len(block)
        # out_list.pop(out_list.index(block))
        out_list[out_list.index(block)] = ["." for _ in block]

        if spaces[space_index] == 0:
            # out_list.pop(replace_index)
            # out_list.insert(space_index + 1, block)
            out_list[replace_index] = block
        else:
            out_list[replace_index] = ["." for _ in range(spaces[space_index])]
            out_list.insert(replace_index, block)
        # print(out_list)


    # out_list = [x for xs in out_list for x in xs]
    out_list = [x if isinstance(x, int) else 0 for xs in out_list for x in xs]
    total = sum([v * j for v, j in enumerate(out_list)])
    print(f"Part_2 total: {total}")


def main():
    test_data = "2333133121414131402"
    data_list = [test_data, read_input()]

    for data in data_list:
        file_blocks = [data[n] for n in range(len(data)) if n % 2 == 0]
        spaces = [data[n] for n in range(len(data)) if n % 2 != 0]

        part_1(file_blocks, spaces)
        part_2(file_blocks, spaces)


if __name__ == '__main__':
    main()


# part 2
# 6023751808409 too low
# 6298265818739 too high


# iterate through the file blocks (separated from spaces) add first id's based on first file block
# then get the id of the last file block in the file and make it a list of id * file blocks,


# iterate though file blocks, with enumerate, if odd add the current file block id as many times as needed
# if even add ids from the last available list, if the list does not have enough items, pop the last item from the file
# blocks list and add highest available id * file block size to list ( the highest available should be updated
# each time the list is too small ) when iteration is finished add the remaining last available list

