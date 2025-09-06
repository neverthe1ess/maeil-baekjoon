a = int(input())

if a < 100:
    print(a)
elif a >= 100:
    count = 99
    for i in range(100, a + 1):
        i = str(i)
        a1 = int(i[0])
        a2 = int(i[1])
        a3 = int(i[2])
        if (a2 - a3) == (a1 - a2):
            count = count + 1
    print(count)
