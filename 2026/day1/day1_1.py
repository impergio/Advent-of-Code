import math

occurrence_by_ID = {} 

with open('input.txt', 'r') as file:
    for line in file:
        ID = line.replace("\n", "")
        if ID in occurrence_by_ID:
            occurrence_by_ID[ID] += 1
        else:
            occurrence_by_ID[ID] = 0

occurrence_by_id_descending = dict(sorted(occurrence_by_ID.items(), key=lambda item: item[1], reverse=True))

top_three_occurrences = list(map(int, list(occurrence_by_id_descending)[0:3]))

result = math.prod(top_three_occurrences)

print(result)