pattern = "roygbv"
          #012345
starting_waypoint = 'r'

def get_program_distance(program: str) -> int:
    distance = 0
    current_waypoint = starting_waypoint
    while program:
        next_waypoint = program[0]

        current_index = pattern.index(current_waypoint)
        next_index = pattern.index(next_waypoint)
        new_distance = get_waypoint_distance(current_index, next_index)

        distance += new_distance

        current_waypoint = next_waypoint
        program = program[1:]

    return distance

def get_waypoint_distance(current_index: int, next_index: int) -> int:
    distance = 0
    while current_index != next_index:
        current_index = (current_index + 1) % 6
        distance += 1

    if distance == 0: # moved to the same letter, on the next part of the repeating pattern.
        return 6
    return distance

if __name__ == '__main__':
    program = ""
    with open('input.txt', 'r') as file:
        for line in file:
            program += line

    print("Distance:", get_program_distance(program))