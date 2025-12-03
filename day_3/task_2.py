# with open ("input_sample.txt", "r") as file:
with open ("input.txt", "r") as file:
    lines = file.read().split("\n")

total_sum = 0
battery_length = 12
iter = 0

# for each line
for line in lines:
    if not line:
        continue
    iter += 1
    # if iter > 2:
    #     break

    numbers = [int(num) for num in line.strip()]
    result = []

    for i in range(battery_length):
        need_to_remain = battery_length - i - 1 # 11
        max_digit = max(numbers[:len(numbers) - need_to_remain])

        result.append(max_digit)
        
        idx = numbers.index(max_digit)
        numbers = numbers[idx+1:]

    # Convert result to number and add to total
    num = int(''.join(map(str, result)))
    total_sum += num


print("total_sum:", total_sum)
# 172787336861064