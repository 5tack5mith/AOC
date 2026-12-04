from collections import Counter
with open("input.txt", "r") as file:
    nums = [int(line.strip()) for line in file]

freq = Counter(nums)
print([num for num, count in sorted(freq.items(), key=lambda x: x[1])[:3]])