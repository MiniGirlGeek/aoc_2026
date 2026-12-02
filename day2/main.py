from collections import Counter
from queue import Empty

with open("input.txt", "r") as file:
    program = file.readline()[:-1]

available_wps = Counter(program)
waypoints = "roygbv"
new_program = ""

waypoints_dict = {}
for i in range(len(waypoints)):
    waypoints_dict[waypoints[i]] = i

robot_pos = 0
new_program = ""
while available_wps.items():
    biggest_move = 6
    for move in range(biggest_move + 1):
        trial_move = biggest_move - move
        trial_pos = (robot_pos + trial_move) % 6
        if waypoints[trial_pos] in available_wps:
            break
    chosen_wp = waypoints[trial_pos]
    new_program += available_wps.pop(chosen_wp) * chosen_wp



total_steps = 0
for move in new_program:
    new_pos = waypoints_dict[move]

    dist = (new_pos - robot_pos + 6) % 6
    if dist == 0:
        dist = 6

    total_steps += dist
    print(f"{waypoints[robot_pos]} -> {move}, {dist} steps, {total_steps} steps taken")

    robot_pos = new_pos
