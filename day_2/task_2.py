with open ("input.txt", "r") as file:
    data = file.read().split(",")

iter=0
total_sum = 0
success_nums = []

for num_range in data:

    # test on fixed iterations
    # iter += 1
    # if iter > 5:
    #     break
    start, end = num_range.strip().split("-")
    for num in range(int(start), int(end) + 1):
        num_string = str(num)
        # print(f"num_string: {num_string}")
        
        for pair_len in range(1, len(num_string)):
            # print(f"pair_len: {pair_len}")

            # all sub numbers
            sub_nums = [num_string[i: i+pair_len] for i in range (0, len(num_string)-pair_len+1)]
            # print(f"sub_nums: {sub_nums}")

            if all(sub_nums[0] == sub_num for sub_num in sub_nums):
                # print(f"found: {sub_nums[0]},\n sub_nums: {sub_nums}")
                total_sum += num
                success_nums.append(num)
                break
            
            # only special subnumbers
            # test: 1010 => [10, 10], pair_len=2
            if len(num_string) % pair_len == 0 and pair_len != 1:
                required_sub_nums = [num_string[i: i+pair_len] for i in range (0, len(num_string)-pair_len+1, pair_len)]
                # print(f"required_sub_nums: {required_sub_nums}")

                if all(required_sub_nums[0] == sub_num for sub_num in required_sub_nums):
                    # print(f"found: {required_sub_nums[0]},\n required_sub_nums: {required_sub_nums}")
                    total_sum += num
                    success_nums.append(num)
                    break
            # print()

print("success_nums:", success_nums)
print("total_sum:", total_sum)