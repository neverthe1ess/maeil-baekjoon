from math import ceil

a, b, v = map(int, input().split())
result = 0

x = (v - b) / (a - b)

print(ceil(x))
