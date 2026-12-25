number1 = round(float(input("first number: ")))
operator = input("operator: ")
number2 = round(float(input("second number: ")))


if operator == "*":
    print(number1 * number2)
elif operator == "+":
    print(number1 + number2)
elif operator == "-":
    print(number1 - number2)
elif operator == "/":
    print(number1 / number2)
else:
    print("i dont know this operator")


    