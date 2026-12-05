# https://www.reddit.com/r/adventofcode/s/HVJ9qpoVuZ
# Received a hint from this comment

def get_num_total_instructions(barcodes: list[str]) -> int:
    instructions = 0
    for barcode in barcodes:
        instructions += get_num_instructions(barcode)

    return instructions

def get_num_instructions(barcode: str) -> int:
    assumed_length = 1
    while True:
        if is_valid_length(barcode, assumed_length):
            return assumed_length
        
        assumed_length += 1

    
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
    barcodes = []
    with open('example.txt', 'r') as file:
        for line in file:
            barcodes.append(line.replace("\n", ''))

    print("Number of total instructions required:", get_num_total_instructions(barcodes))