with open("day2.txt") as f:
    text = f.read()
    text = text.strip()

color_to_num = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

count_dict = {}

for line in text:
    if line in count_dict:
        count_dict[line] += 1
    else:
        count_dict[line] = 1

position = 0
total = 0

for r in range(len(text)):

    best_num = None
    best_steps = 0

    for x in color_to_num:

        if x not in count_dict or count_dict[x] == 0:
            continue

        y = color_to_num[x]

        steps = y - position
        if steps <= 0:
            steps += 6

        if steps > best_steps:
            best_steps = steps
            best_num = x

    count_dict[best_num] -= 1
    total += best_steps
    position = color_to_num[best_num]

print(total)


    

    
