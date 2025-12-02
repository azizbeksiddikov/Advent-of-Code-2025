import os


with open ("input.txt", "r") as file:
    data = file.read()

key = 0
current_point = 50
for line in data.split("\n"):
    if not line:
        continue
    direction = line[0]
    distance = int(line[1:])

    if direction == "R":
        current_point = (current_point + distance) % 100
    elif direction == "L":
        current_point = (current_point - distance) % 100

    if current_point == 0:
        key += 1

print("key:", key)