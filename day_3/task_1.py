# with open ("input_sample.txt", "r") as file:
with open ("input.txt", "r") as file:
    lines = file.read().split("\n")

total_sum = 0
iter = 0

# for each line
for line in lines:
    if not line:
        continue
    iter += 1
    # if iter > 2:
    #     break

    # first largest number=> second largest number
    line_dict = {}
    
    numbers = [int(num) for num in line.strip()]

    first_digit = max(numbers[:-1])
    first_digit_index = numbers.index(first_digit)

    next_nums = numbers[first_digit_index+1:]
    second_digit = max(next_nums)

    num = int(f"{first_digit}{second_digit}")
    # print(f"iter: {iter}, num: {num}")
    total_sum += num

print("total_sum:", total_sum)

# 17359