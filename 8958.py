lineCount = int(input())
for _ in range(lineCount):
    sum = 0
    testCase = input()
    miniIndex = 1
    for a in testCase:
        if a == 'O':
            sum += miniIndex
            miniIndex = miniIndex + 1
        else:
            miniIndex = 1
    print(sum)