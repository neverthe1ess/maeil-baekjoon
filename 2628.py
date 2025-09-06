a, b = map(int, input().split())
line = int(input())
width = [0, a]
length = [0, b]

for _ in range(line):
    method, number = map(int, input().split())
    if method == 0:
        length.append(number)
    else:
        width.append(number)

width = sorted(width)
length = sorted(length)

area = 0
for i in range(1, len(width)):
    for j in range(1, len(length)):
        partWidth = width[i] - width[i - 1]
        partLength = length[j] - length[j - 1]
        area = max((partLength * partWidth), area)

print(area)