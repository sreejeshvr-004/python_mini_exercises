def add(a,b):
    return a + b


def subtract(a,b):
    return a - b



def multiply(a,b):
    return a * b 


def division(a,b):
    return a/b


def remainder(a,b):
    return a%b

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the Second number:"))
print("1.Add 2.Subtract 3.Multiply 4.Division 5.Remainder") 
choice = input("Enter the choice:")
if choice =="1":
    result = add(num1,num2)
elif choice =="2":
    result = subtract(num1,num2)    
elif choice =="3":
    result = multiply(num1,num2)
elif choice =="4":
    result = division(num1,num2)    
elif choice =="5":
    result = remainder(num1,num2)
else :
    print("invalid choice") 
    exit()
print("Result:",result)