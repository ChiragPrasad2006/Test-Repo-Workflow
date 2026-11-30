def generate_primes(n: int) -> list[int]:
    is_prime = [True] * (n + 1)

    if n >= 0:
        is_prime[0] = False
    if n >= 1:
        is_prime[1] = False

    number = 2
    while number * number <= n:
        if is_prime[number]:
            multiple = number * number
            while multiple <= n:
                is_prime[multiple] = False
                multiple += number
        number += 1

    primes = []
    for number in range(2, n + 1):
        if is_prime[number]:
            primes.append(number)

    return primes
