def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def calculator():
    print("Simple Calculator")
    print("-" * 20)
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")

    while True:
        choice = input("\nChoose operation (1-5): ")

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Try again.")
            continue

        a = float(input("First number: "))
        b = float(input("Second number: "))

        operations = {"1": add, "2": subtract, "3": multiply, "4": divide}
        result = operations[choice](a, b)
        print(f"Result: {result}")

if __name__ == "__main__":
    calculator()
