caseCount = int(input())
for _ in range(caseCount):
    R, S = input().split()
    R = int(R)
    for char in S:
        print(char * R, end="")
    print()