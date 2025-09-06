a = int(input())
b = int(input())
c = int(input())

mul = a * b * c

mulStr = str(mul)
list = [0] * 10

for i in mulStr:
    index = int(i)
    list[index] = list[index] + 1

for result in list:
    print(result)