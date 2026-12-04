test_forest = [[1 if char == "#" else 0 for char in row] for row in open("test.txt", "r").read().split("\n")[:-1]]
forest = [[1 if char == "#" else 0 for char in row] for row in open("input.txt", "r").read().split("\n")[:-1]]

def tree_walk(x, y, forest):
    '''check by incrementally walking away from the tree, how many squares this tree is in'''
    length = len(forest)
    width = len(forest[0])

    i = 1
    square_count = 0

    while i + y < length and i + x < width:
        if forest[i + y][i + x] == 1 and forest[y][i + x] == 1 and forest[i + y][x] == 1:
            square_count += 1
        i += 1


    return square_count

x, y = 0, 0
forest_square_count = 0

for row in test_forest:
    for tree in row:
        if tree:
            forest_square_count += tree_walk(x, y, test_forest)
        x += 1
    y += 1
    x = 0

print(forest_square_count)

x, y = 0, 0
forest_square_count = 0
# For every tree in the forrest, count how many squares its a part of and keep a running total
for row in forest:
    for tree in row:
        if tree:
            forest_square_count += tree_walk(x, y, forest)
        x += 1
    y += 1
    x = 0

print(forest_square_count)
