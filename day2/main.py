with open("input.txt", "r") as file:
    program = file.readline()[:-1]

waypoints = "roygbv"

waypoints_dict = {}
for i in range(len(waypoints)):
    waypoints_dict[waypoints[i]] = i

robot_pos = 0

total_steps = 0
for move in program:
    new_pos = waypoints_dict[move]

    dist = (new_pos - robot_pos + 6) % 6
    if dist == 0:
        dist = 6

    total_steps += dist
    print(f"{waypoints[robot_pos]} -> {move}, {dist} steps, {total_steps} steps taken")

    robot_pos = new_pos
