with open ("input.txt", "r") as file:
    data = file.read()

key = 0
current_point = 50
for line in data.split("\n"):
    if not line:
        continue
    direction = line[0]
    distance = int(line[1:])

    # add full rotations 
    new_distance = distance % 100
    additional_key = distance // 100
    prev_point = current_point

    if direction == "R":
        current_point = current_point + new_distance
        if current_point >= 100:
            current_point -= 100
            additional_key += 1
    elif direction == "L":
        current_point = current_point - new_distance
        if current_point < 0:
            current_point += 100
            if prev_point != 0: # because already counted when at 0
                additional_key += 1
        if current_point == 0:
            additional_key += 1

    key += additional_key

print("key:", key)