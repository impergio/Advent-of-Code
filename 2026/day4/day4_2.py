def get_num_instructions(barcode: str) -> int:
    assumed_length = 1
    while True:
        if is_valid_length(barcode, assumed_length):
            break

        assumed_length += 1

    return assumed_length

def is_valid_length(barcode: str, assumed_length: int) -> bool:
    barcode_length = len(barcode) 

    for i in range(assumed_length):
        valid_letter = barcode[i]
        for index in range(i + assumed_length, barcode_length, assumed_length):
            if not (barcode[index] == '?' or barcode[index] == valid_letter): # Can either be wildcard or same as the first letter of that repetition
                if valid_letter == '?':
                    valid_letter = barcode[index] # Replace wildcard with first spotted color
                else:
                    return False

    return True

if __name__ == '__main__':
    barcode = ""
    with open('input.txt', 'r') as file:
        for line in file:
            barcode += (line.replace("\n", ''))

    print("Number of total instructions required:", get_num_instructions(barcode))