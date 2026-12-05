nums = open("day1/input.txt").read().split("\n")
count = {}
for num in nums:
    if num in count:
        count[num] += 1
    else:
        count[num] = 1
sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=False)
print(int(sorted_count[0][0]) * int(sorted_count[1][0]) * int(sorted_count[2][0]))