from day2_1 import get_program_distance, get_waypoint_distance

pattern = "roygbv"
          #012345
starting_waypoint = 'r'

def rearrange_program(program: str) -> str:
    rearranged = ""
    current_waypoint = starting_waypoint

    while program:
        next_waypoint = get_farthest_waypoint(current_waypoint, program) 

        rearranged += next_waypoint

        current_waypoint = next_waypoint

        program = remove_waypoint(program, next_waypoint)
        
        if not program:
            break
        
    return rearranged

def get_farthest_waypoint(current_waypoint: str, program: str) -> str:
    seen_waypoints = set()

    while program and len(seen_waypoints) < len(pattern):
        seen_waypoints.add(program[0])
        program = program[1:]

    max_distance = 0
    farthest_waypoint = ''
    current_index = pattern.index(current_waypoint)
    for waypoint in seen_waypoints:
        next_index = pattern.index(waypoint)
        current_distance = get_waypoint_distance(current_index, next_index)

        if current_distance > max_distance:
            farthest_waypoint = waypoint
            max_distance = current_distance

    return farthest_waypoint

def remove_waypoint(program: str, waypoint: str) -> str:
    new_program = ""
    for i in range(len(program)):
        if program[i] != waypoint:
            new_program += program[i]
        else:
            break
    new_program += program[i + 1:]

    return new_program

if __name__ == '__main__':
    program = ""
    with open('input.txt', 'r') as file:
        for line in file:
            program += line

    rearranged = rearrange_program(program)
    print("Distance:", get_program_distance(rearranged))