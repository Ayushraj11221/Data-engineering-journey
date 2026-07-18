#====Understanding the importance of return====
print("====simple number doubling program====")
def add(a,b):
    return a+b
print()
number1=int(input("Enter your first number: "))
number2=int(input("Enter your second number: "))
result=add(number1,number2)
print("The addition of both numbers is: ",result)
print("The double of both numbers is: ",result*2)
