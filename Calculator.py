#------------Calculator program--------------
def main():
    print("=====================================\n Welcome to the calculator program!\n=====================================")
    print("Choose which operation to do")
    print("[1]: Addition")
    print("[2]: Subtraction")
    print("[3]: Multiplication")
    print("[4]: Division")
    print("[5]: Percentage")
    print("[6]: Power")
    print("[7]: Square Root")
    print("[8]: Custom Calculations")
    print("[9]: Exit")
    choice = input("Enter your choice: ")
    match choice:
        case "1":
            addition()
        case "2":
            subtraction()
        case "3":
            multiplication()
        case "4":
            division()
        case "5":
            percentage()
        case "6":
            power()
        case "7":
            square_root()
        case "8":
            custom_calculations()
        case "9":
            print("Exiting the program.")
        case _:
            print("Invalid choice. Please try again.")
def addition():
    total = 0
    while True:
        num = input("Enter number: ")
        if num == "":
            break
        total += float(num)
    print("The sum is:", total)
    keep_going()
def subtraction():
    total = float(input("Enter first number: "))
    while True:
        num = input("Enter number: ")
        if num == "":
            break
        total -= float(num)
    print("The difference is:", total)
    keep_going()
def multiplication():
    total = 1
    while True:
        num = input("Enter number: ")
        if num == "":
            break
        total *= float(num)
    print("The product is:", total)
    keep_going()
def division():
    total = float(input("Enter first number: "))
    while True:
        num = input("Enter number: ")
        if num == "":
            break
        try:
            num = float(num)
            if num == 0:
                print("Cannot divide by zero. Please enter a non-zero number.")
                continue
            total /= float(num)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    print("The quotient is:", total)
    keep_going()
def percentage():
    total = float(input("Enter the number: "))
    percent = float(input("Enter the percentage: "))
    print("The result is:", total * percent / 100)
    keep_going()
def power():
    base = float(input("Enter the base number: "))
    exponent = float(input("Enter the exponent: "))
    print("The result is:", base ** exponent)
    keep_going()
def square_root():
    num = float(input("Enter the number: "))
    print("The square root is:", num ** 0.5)
    keep_going()
def custom_calculations():
    expression = input("Enter the expression (e.g., 2 + 3 * 4): ")
    try:
        result = eval(expression)
        print("The result is:", result)
    except Exception as e:
        print("Error in calculation:", e)
    keep_going()
def keep_going():
    while True:
        keep_going = input("Do you want to perform another operation? (yes/no): ")
        if keep_going.lower() == "yes":
            return main()
        elif keep_going.lower() == "no":
            print("Exiting the program.")
        else:
            print("Invalid input.")
main()
