# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low, high):
    if low > high:
        return -1
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if values[middle] < target:
        return binary_search(values, target, middle + 1, high)
    return binary_search(values, target, low, middle - 1)

def describe_task(task="General task", priority="Normal"):
    global operation_count
    operation_count += 1
    print("Task:", task, "| Priority:", priority)

def main():
    global operation_count
    while True:
        print("\n1. Fibonacci  2. Factorial  3. Recursive list sum  4. Binary search")
        print("5. Default/keyword arguments and scope  6. Data pipeline  0. Exit")
        choice = input("Choose: ")
        try:
            if choice == "1":
                n = int(input("Number of terms (0-20): "))
                if not 0 <= n <= 20:
                    print("Enter a value from 0 to 20.")
                    continue
                print([fibonacci(i) for i in range(n)])
                operation_count += 1
            elif choice == "2":
                n = int(input("Non-negative integer: "))
                if n < 0 or n > 900:
                    print("Enter a value from 0 to 900.")
                    continue
                print("Factorial:", factorial(n))
                operation_count += 1
            elif choice == "3":
                values = [int(x) for x in input("Enter integers separated by spaces: ").split()]
                print("Recursive sum:", recursive_sum(values))
                operation_count += 1
            elif choice == "4":
                values = sorted(int(x) for x in input("Enter integers separated by spaces: ").split())
                target = int(input("Value to find: "))
                print("Sorted list:", values)
                print("Index:", binary_search(values, target, 0, len(values) - 1))
                operation_count += 1
            elif choice == "5":
                describe_task()
                describe_task(task="Prepare report", priority="High")
                print("Global operation_count:", operation_count)
            elif choice == "6":
                values = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
                clean = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                squared = list(map(lambda x: x ** 2, evens))
                discounted = list(map(lambda x: round(x * 0.90, 2), evens))
                print("Non-negative values:", clean)
                print("Even values:", evens)
                print("Squared values:", squared)
                print("Values after 10% discount:", discounted)
                operation_count += 1
            elif choice == "0":
                print("Total operations executed:", operation_count)
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input. Please enter the requested numeric values.")

if __name__ == "__main__":
    main()
