pattern = "roygbv"
          #012345
starting_waypoint = 'r'

program = ""
with open('input.txt', 'r') as file:
    for line in file:
        program += line

distance = 0
current_waypoint = starting_waypoint
while program:
    next_waypoint = program[0]

    next_index = pattern.index(next_waypoint)
    current_index = pattern.index(current_waypoint)

    new_distance = 0
    while current_index != next_index:
        current_index = (current_index + 1) % 6
        new_distance += 1

    if new_distance != 0:
        distance += new_distance
    else:
        distance += 6 # moved to the same letter, on the next part of the repeating pattern.

    current_waypoint = next_waypoint
    program = program[1:]

print("Distance:", distance)