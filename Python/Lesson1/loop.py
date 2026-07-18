#welcome to day 2 
#A practice program to make a simple number sorter
print("=======Data-Sorter=======")
print()
print("*Don't use spaces")
print("*Only single digits allowed")
num_string=int(input("Enter your numbers: "))
num1=num_string
result=0
print("1.Addition")
print("2.Reverse")
choice=int(input("Enter your operation of choice: "))
if choice==1:
    while(num1 !=0):
       result=result+(num1%10)
       num1=num1//10
    print(f"The Addition of the digits: {num_string}is: {result}")
elif choice==2 :
    num1=num_string
    result=0
    rev=1
    while(num1!=0):
        result=result*10+(num1%10)
        num1=num1//10     
    print(f"The reverse of The given number= {num_string} is: {result}")
