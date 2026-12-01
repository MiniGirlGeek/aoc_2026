with open("day_1.txt", "r") as file:
    input = {}
    largest_key = [None, None, None]
    for line in file:
        line_num = int(line)
        if line_num in input:
            input[line_num] += 1
        else:
            input[line_num] = 1

        if line_num not in largest_key:
            if largest_key[0] == None:
                largest_key = [line_num, None, None]

            elif largest_key[1] == None:
                largest_key = [largest_key[0], line_num, None]

            elif largest_key[2] == None:
                largest_key = [largest_key[0], largest_key[1], line_num]

            elif input[line_num] > input[largest_key[0]]:
                    largest_key[0] = line_num

            elif input[line_num] > input[largest_key[1]]:
                    largest_key[1] = line_num

            elif input[line_num] > input[largest_key[2]]:
                largest_key[2] = line_num


smallest_keys = sorted(input.items(), key=lambda x: x[1])[0:3]

answer = 1
for key in largest_key:
    answer = answer * key
print(answer)

answer = 1
for key, value in smallest_keys:
    answer = answer * key
print(answer)
