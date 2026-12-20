n1 = int(input("Enter the first num: "))
n2 = int(input("Enter the second num: "))

operation = int(input('''Enter the Operation you wanna perform: 
    1. Addition
    2.Subtraction
    3.Multiplication
    4.Division

'''))

if operation == 1:
    print("Ans:" ,n1+n2)
elif operation == 2:
    print("Ans:" ,n1-n2)
elif operation == 3:
    print("Ans:" ,n1*n2)
elif operation == 4:
    print("Ans:" ,n1/n2)

#Ik there's lot to do