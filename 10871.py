a, b = map(int, input().split())

number_list = input().split()

for i in number_list:
    i = int(i)
    if i < b:
        print(i, end=' ')