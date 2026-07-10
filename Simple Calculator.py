def simple_calculator(a,b,operation):
    try:
        a=float(a)
        b=float(b)
        if operation=="+":
            print(f"{a} + {b} = {a+b}")
        elif operation=="-":
            print(f"{a} - {b} = {a-b}")
        elif operation=="*":
            print(f"{a} x {b} = {a*b}")
        elif operation=="/":
            print(f"{a} / {b} = {a/b}")
        else:
            print("Invalid operation. Give only the operation mentioned. Try Again! ")
    except ZeroDivisionError:
        print("Division cannot happen with 0. Try again!")
    except ValueError:
        print("You haven't entered valid numbers. Try Again!")
    
print("Welcome to online Simple Calculator!!")
a= input("Enter the first number: ")
b= input("Enter the second number: ")
operation= input("Enter the operation that you want to do (+, -, *, /): ")
simple_calculator(a,b,operation)