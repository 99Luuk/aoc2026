with open("day2.txt") as f:
    text = f.read()
    text = text.strip()
    
color_to_num = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

position = 0
total = 0

best_num = 0

for letter in text:
    color_num = color_to_num[letter]

    steps = color_num - position
    if steps <= 0:
        steps += 6
    total += steps

    position = color_num

for i in range(len(text)):
    for n in color_to_num:
        if color_to_num[n] != 0:
            continue

print(total)
