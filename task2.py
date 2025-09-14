print("simple calculator")
print("choose an operation :")
print("1. addition(+)")
print("2. subtraction(-)")
print("3. multiplication(*)")
print("4. division(/)")
num1=float(input("enter the first number: "))
num2= float(input("enter second number: "))
choice=input("enter operation (+,-,*,/):")
if choice=='+':
    result=num1+num2
elif choice=='-':
    result=num1-num2
elif choice=='*':
    result=num1*num2
elif choice== "/":
    if num2 != 0:
        result=num1/num2
    else:
        result="Error division by zero is not allowed"
else:
    result="Invalid operation choice"
print("Result: ",result)