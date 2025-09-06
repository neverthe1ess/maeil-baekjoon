testCaseCount = int(input())
for _ in range(testCaseCount):
    testCase = input().split()
    studentCount = int(testCase.pop(0))
    sum = 0
    for score in testCase:
        sum += int(score)
    average = sum / len(testCase)
    count = 0
    for score in testCase:
        student = int(score)
        if(student > average):
            count = count + 1
    result = count / len(testCase)
    print(f"{result: .3%}")