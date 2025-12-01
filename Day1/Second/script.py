state, counter, file = 50, 0, open("input.txt", 'r')
for line in file:
    direction, value = line[0], int(line[1:-1])
    for _ in range(value):
        if direction == 'R':
            state += 1
        elif direction == 'L':
            state -= 1
    
        state %= 100
        if state == 0:
            counter += 1

print(counter)