num1 = int(input("please enter number1"))
num2 = int(input("please enter number2"))
operator = input("please provide operator")
if operator == "+":
    print(f"addition of 2 numbers is: {num1+num2}")
elif operator == "-":
    print(f"subtraction of 2 numbers is: {num1-num2}")
elif operator == "*":
    print(f"multiplication of 2 numbers is: {num1*num2}")
elif operator == "/":
    print(f"division of 2 numbers is: {num1/num2}")
else:
    print("pleaswe provide valid operator")
    
