def calculator():
    print("--- Simple Python Calculator ---")
    print("Operations: +, -, *, /  (Type 'q' to quit)")

    while True:
        operator = input("\nEnter operation (+, -, *, /): ")

        if operator.lower() == 'q':
            print("Exiting...")
            break

        if operator not in ('+', '-', '*', '/'):
            print("Invalid operator. Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                result = num1 / num2

            print(f"Result: {num1} {operator} {num2} = {result}")

        except ValueError:
            print("Error: Please enter valid numbers.")
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")


if __name__ == "__main__":
    calculator()