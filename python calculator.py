import math

operations = {
    "+": lambda a,b: a + b,
    "-": lambda a,b: a - b,
    "*": lambda a,b: a * b,
    "/": lambda a,b: a / b,
    "//": lambda a,b: a // b,
    "**": lambda a,b: a ** b,
    "sqrt": lambda a: math.sqrt(a),  
    "round": lambda a: round(a),
    "sin": lambda a: math.sin(a),
    "cos": lambda a: math.cos(a),
    "tan": lambda a: math.tan(a)
}

while True:
    next_action = input("\nType 'calc' to do math or 'exit' to quit: ").lower()

    if next_action == "exit":
        print("Goodbye")
        break

    elif next_action == "calc":
        operator = input("Enter operator (+, -, *, /, //, **, sqrt, round, sin, cos, tan): ")

        if operator in ["sqrt", "round",]:
            num = float(input("Enter Number: "))
            result = operations[operator](num)

        elif operator in ["sin", "cos", "tan"]:
            num = float(input("Enter angle in degrees: "))
            num = math.radians(num) 
            result = operations[operator](num)

        elif operator in ["+", "-", "*", "/", "//", "**"]:
            num1 = float(input("Input Number 1: "))
            num2 = float(input("Input Number 2: "))

            if operator in ["/", "//"] and num2 == 0:
                print("Cannot divide by zero.")
                continue

            result = operations[operator](num1, num2)

        else:
            print("Invalid operator")
            continue 


        print("Result:", int(result) if isinstance(result, float) and result.is_integer() else result)

    else:
        print("Invalid option. Type 'calc' or 'exit'")