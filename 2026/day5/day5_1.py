from itertools import product

def get_sum_button_presses(buttons: list[str], button_presses: int) -> int:
    button_combinations = []
    for i in range(button_presses + 1):
        button_combinations += product(buttons, repeat=i)

    results = set()
    for combination in button_combinations:
        result = 0
        for button in combination:
            if button[0] == '*':
                number = int(button[1:])
                result *= number
            elif button[0] == '/':
                number = int(button[1:])
                result //= number
            elif button[1:3] == "->":
                A = button[0]
                B = button[3]
                result = int(str(result).replace(A, B))
            elif button == "oct":
                result = int(oct(result)[2:])
            elif button == "bksp":
                value = str(result)[:-1]
                if value:
                    result = int(value)
                else:
                    result = 0
            else:
                result = int(str(result) + button)

            results.add(result)

    return sum(results)

if __name__ == '__main__':
    input  = ""
    with open('input.txt', 'r') as file:
        for line in file:
            input += line.replace('[', '').replace(']', '')

    buttons = input.split()
    print(buttons)

    print("Sum of numbers reachable by at most three button presses:", get_sum_button_presses(buttons, 3))