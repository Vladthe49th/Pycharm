# Check if the num is prime
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# Generator
def prime_generator(limit):
    for num in range(2, limit + 1):
        if is_prime(num):
            yield num

# Sum of the first primes
def sum_first_n_primes(n):
    count = 0
    total = 0


    for prime in prime_generator(10**6):
        total += prime
        count += 1
        if count == n:
            break

    return total

# Armstrong numbers
def armstrong_numbers(start, end):
    for num in range(start, end + 1):
        digits = str(num)
        power = len(digits)
        total = sum(int(d) ** power for d in digits)

        if total == num:
            yield num




def main():
    print("Work with generators")

    # 1. Prime nums
    limit = int(input("Enter limit for prime numbers: "))
    primes = list(prime_generator(limit))
    print(f"Primes until {limit}:")
    print(primes)

    # 2. Sum of primes
    n = int(input("\nHow many prime nums do we need to sum up? "))
    total = sum_first_n_primes(n)
    print(f"Sum of the first {n} prime nums: {total}")

    # 3. Armstrong nums
    start = int(input("\nStart the armstrong number diapazon: "))
    end = int(input("Enter the end of diapazon: "))
    armstrong_list = list(armstrong_numbers(start, end))

    print(f"Armstrong nums in diapazon [{start}, {end}]:")
    print(armstrong_list)

