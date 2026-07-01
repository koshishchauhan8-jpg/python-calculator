def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiplication(a,b):
    return a * b
def division(a,b):
    if b==0:
        return"Not Divisible"

    return a / b

while True:
    print("\n CALCULATOR")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choose=int(input("input your choice= "))

    if choose==5:
        print("Goodbye")
        break

    if choose not in [1, 2, 3, 4]:
        print("Invalid choice")
        continue

    num1=int(input("Enter Number1= "))
    num2=int(input("Enter number2= "))

    if choose==1:
        print("Solution=",add(num1,num2))
    elif choose==2:
        print("Solution=",subtract(num1,num2))
    elif choose==3:
        print("Solution=",multiplication(num1,num2))
    elif choose==4:
        print("Solution=",division(num1,num2))
    else:
        print("Invalid choice")
