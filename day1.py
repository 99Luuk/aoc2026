with open("day1.txt") as f:
    text = f.read()

lines = text.splitlines()

line_dict = {}

for line in lines:
    line = int(line)
    line_count += 1
    if line in line_dict:
        line_dict[line] += 1
    else:
        line_dict[line] = 1
        dict_count += 1

highest_3 = sorted(line_dict.items(),key=lambda p: p[1],  reverse=True)[:3]

total = 1

for i in highest_3:
    total *= i[0]
    
print(total)

