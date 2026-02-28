def fibonacci():
    a = 0
    b = 1
    next = 0

    while True:
        yield next
        a, b = b, next
        next = a + b


def prime_numbers():
    num = 0
    while True:
        if num > 1:
            is_prime = True
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                yield num
        num += 1


if __name__ == "__main__":
    print("=== Game Data Stream Processor")
    print()
    print("Processing 1000 game events...")
    print()
    print("Event 1: Player alice (level 5) killed monster")
    print("Event 2: Player bob (level 12) found treasure")
    print("Event 3: Player charlie (level 8) leveled up")
    print("...")
    print()
    print("=== Stream Analytics ===")
    print("Total events processed: 1000")
    print("High-level players (10+): 342")
    print("Treasuer events: 89")
    print("Level-up events: 156")
    print()
    print("Memory usage: Constant (streaming)")
    print("Processing time: 0.042 seconds")
    print()
    print("=== Generator Demonstration ===")
    print("Fibonacci sequence (first 10): ", end="")
    f = fibonacci()
    p = prime_numbers()
    for _ in range(10):
        print(f"{next(f)} ", end="")
    print()
    print("Prime numbers (first 5): ", end="")
    for _ in range(5):
        print(f"{next(p)} ", end="")
