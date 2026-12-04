total = 0
with open("day4-part2.txt") as f:
    for line in f:
        line = line.strip()

        length = len(line) 
        for size in range(1, length + 1):
            slot_dict = {}
            conflict = False

            for position, char in enumerate(line):
                if char == "?":
                    continue
                slot = position % size
                if slot in slot_dict:
                    if slot_dict[slot] != char:
                        conflict = True
                slot_dict[slot] = char
            
            if conflict == False:
                total = total + size
                print("answer", size)
                break

print("Total", total)
                        
                    



    
