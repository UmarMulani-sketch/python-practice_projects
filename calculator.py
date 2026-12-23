num1 = float(input("Enter first number: "))
opretor = input("What you want to do (+,-,* or /): ")
num2 = float(input("Enter second number: "))

if(opretor == "+"):
    print(num1+num2)
elif(opretor == "-"):
    print(num1 - num2)
elif(opretor == "*"):
    print(num1 * num2)
elif(opretor == "/"):
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(num1 / num2)
else:
    print("Invalid input")