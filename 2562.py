max = 0
attempt = 0
for i in range(1, 10):
    a = int(input())
    if(max < a):
        max = a
        attempt = i

print(max)
print(attempt)