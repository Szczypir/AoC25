state, counter, file = 50, 0, open("input.txt", 'r')
for line in file:
    direction, value = line[0], int(line[1:-1])
    if direction == 'R':
        state += value
    elif direction == 'L':
        state -= value
    
    state %= 100
    if state == 0:
        counter += 1

print(counter)