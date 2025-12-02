with open ("input.txt", "r") as file:
    data = file.read().split(",")

total_sum = 0
for num_range in data:
    start, end = num_range.strip().split("-")
    for num in range(int(start), int(end) + 1):
        num_string = str(num)

        # if even length
        if len(num_string) % 2 == 0:
            half = len(num_string) // 2
            if num_string[:half] == num_string[half:]:
                total_sum += num

print("total_sum:", total_sum)
