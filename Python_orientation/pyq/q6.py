def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def mul(n1,n2):
    return n1*n2
def div(n1,n2):
    return n1/n2
while True:
    a=int(input("Enter first number:"))
    b=int(input("Enter second number:"))
    c=int(input("Enter your choice: 1.Add 2.Sub 3.Mul 4.Div 5.Exit"))
    if c==1:
        print("Sum=",add(a,b))
    elif c==2:
        print("Sub=",sub(a,b))
    elif c==3:
        print("Mul=",mul(a,b))
    elif c==4:
        if b==0:
            print("Division by zero is not allowed.")
        else:
            print("Div=",div(a,b))
    elif c==5:
        print("Exiting the program.")
        break