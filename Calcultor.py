print("Welcome")
A=float(input("Enter the num1:"))
C=input("Enter the Operator")
B=float(input("Enter the num2 "))
if C=="+":
    print("Result:",A+B)
elif C=="-":
    print("Result:",A-B)
elif C=="*":
    print("Result:",A*B)
elif C=="/":
    if B==0:
        print("Cannot divide the Number")
    else:
        print("Result:",A/B)
else:
    print("Cannot calculate the value")
