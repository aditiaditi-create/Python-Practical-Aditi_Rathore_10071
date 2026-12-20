# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 1
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite


def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def is_armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)


def is_palindrome(n):
    return str(n) == str(n)[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def read_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input! Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def option_prime():
    n = read_int("Enter a number (>=2): ", 2)
    print(f"Prime factors of {n}: {prime_factors(n)}")
    print(f"{n} is {'a prime' if is_prime(n) else 'not a prime'} number.")


def option_arm_pal():
    n = read_int("Enter a number (>=0): ", 0)
    print(f"{n} Armstrong? {'Yes' if is_armstrong(n) else 'No'}")
    print(f"{n} Palindrome? {'Yes' if is_palindrome(n) else 'No'}")


def option_gcd_lcm():
    a = read_int("Enter first number (>=1): ", 1)
    b = read_int("Enter second number (>=1): ", 1)
    g = gcd(a, b)
    l = (a * b) // g                  # arithmetic operators
    print(f"GCD = {g}, LCM = {l}")


def option_pyramid():
    rows = read_int("Enter number of rows: ", 1)
    for i in range(1, rows + 1):                 # nested loops
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid")
        print("5. Future option (coming soon)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("Invalid choice, try again.")
            continue                              # re-prompt
        if choice == "0":
            print("Goodbye!")
            break                                 # exit
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_arm_pal()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        elif choice == "5":
            pass                                  # placeholder for future option


if __name__ == "__main__":
    main()
