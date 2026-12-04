import math

test_forest = [[1 if char == "#" else 0 for char in row] for row in open("test.txt", "r").read().split("\n")[:-1]]
forest = [[1 if char == "#" else 0 for char in row] for row in open("input.txt", "r").read().split("\n")[:-1]]

def tree_walk(x, y, forest, checked):
    '''check by incrementally walking away from the tree, how many squares this tree is in'''
    length = len(forest)
    width = len(forest[0])

    i = 1
    square_count = 0

    #max_diag = math.ceil(((length)**2 + (width)**2)**0.5)

    while i + y <= 2*length and i + x <= 2*width:
        i_x = 0
        i_y = i
        for c in range(i + 1):
            i_x += 1
            i_y -= 1

            a_y = i_y
            a_x = i_x

            b_y = a_y + i_x
            b_x = a_x - i_y

            c_y = b_y - i_y
            c_x = b_x - i_x

            square = frozenset([(x, y), (a_x + x, a_y + y), (b_x + x, b_y + y), (c_x + x, c_y + y)])
            if square not in checked:
                checked.add(square)

                if (
                        0 <= a_y + y < length
                    and 0 <= b_y + y < length
                    and 0 <= c_y + y < length
                    and 0 <= a_x + x < width
                    and 0 <= b_x + x < width
                    and 0 <= c_x + x < width
                ):
                        '''test_area = [['.' for i in range(width)] for j in range(length)]
                        test_area[y][x] = '*'
                        test_area[a_y + y][a_x + x] = '*'
                        test_area[b_y + y][b_x + x] = '*'
                        test_area[c_y + y][c_x + x] = '*'

                        print("\n".join([" ".join(row) for row in test_area]))
                        print("\n *----------------------------* \n")'''

                        if forest[a_y + y][a_x + x] == 1 and forest[b_y + y][b_x + x] == 1 and forest[c_y + y][c_x + x] == 1:
                            square_count += 1

        i += 1

    return square_count

x, y = 0, 0
forest_square_count = 0
checked = set()

for row in test_forest:
    for tree in row:
        if tree:
            forest_square_count += tree_walk(x, y, test_forest, checked)
        x += 1
    y += 1
    x = 0

print(forest_square_count)

x, y = 0, 0
forest_square_count = 0
checked = set()
# For every tree in the forrest, count how many squares its a part of and keep a running total
for row in forest:
    for tree in row:
        if tree:
            forest_square_count += tree_walk(x, y, forest, checked)
        x += 1
    y += 1
    x = 0

print(forest_square_count)
