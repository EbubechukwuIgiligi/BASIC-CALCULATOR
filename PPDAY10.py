
# BASIC CALCULATOR

def calculator():
    print(r""" ______________________

|  __________________  |
| |                0 | |
| |__________________| |
|  ___  ___  ___  ___  |
| | 7 | | 8 | | 9 | | / | |
| |___| |___| |___| |___| |
|  ___  ___  ___  ___  |
| | 4 | | 5 | | 6 | | * | |
| |___| |___| |___| |___| |
|  ___  ___  ___  ___  |
| | 1 | | 2 | | 3 | | - | |
| |___| |___| |___| |___| |
|  ___  ___  ___  ___  |
| | 0 | | . | | = | | + | |
| |___| |___| |___| |___| |
|______________________|
""")
    num1 = int(input(" enter the first number: "))

    continue_calculation = True
    while continue_calculation:
        def add(n1, n2):
            return n1 + n2

        def subtract(n1, n2):
            return n1 - n2

        def multiply(n1, n2):
            return n1 * n2

        def divide(n1, n2):
            return n1 / n2

        operations_dict = {"+": add,
                           "-": subtract,
                           "*": multiply,
                           "/": divide,}
        for symbols in operations_dict :
            print(symbols)
        operation = input("pick an operation: ")
        num2 = int(input("enter the next number: "))
        answer = operations_dict[operation](num1, num2)
        print(f"{num1} {operation} {num2} = {answer}")

        to_continue = input(f"type 'y' to continue calculating with {answer} or 'n' to start a new calculation: ").lower()
        if to_continue == "y":
            num1 = answer
        elif to_continue == "n":
            print("\n" * 100)
            num1 = int(input(" enter the first number: "))
        else :
            continue_calculation = False


calculator()

