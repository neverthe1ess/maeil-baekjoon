def is_prime(number):
    if number == 1:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True

T = int(input())

for _ in range(T):
    a = int(input())
    primeLeft = a // 2
    primeRight = a // 2

    while not (is_prime(primeLeft) and is_prime(primeRight)):
        primeLeft = primeLeft - 1
        primeRight = primeRight + 1

    print(primeLeft, primeRight)



