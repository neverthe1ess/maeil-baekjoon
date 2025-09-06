N = int(input())

line = input().split()
for number in line:
    number = int(number)
    if number == 1:
        N = N - 1
        continue
    for i in range(2, number):
        if number % i == 0:
            N = N - 1
            break
print(N)


