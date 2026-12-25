#simple menu made to demonstrate the use of  Break,Continue,and Pass
import sys
print("======Data entry filter======")
print()
print("*Don't use spaces")
print("*no zeros alllowed") 
orig_num=int(input("Enter your numbers you want to print: "))
print("1.Show horizontally")
print("2.Show vertically")
operation=int(input("Select opeation from above: "))
print()
print("A. filter number")
print("B. kill program at a specified position")
choice=input("Enter your choice: ")
if choice.lower()=="a":
   num_filter=int(input("Enter the numbers you want to filter: "))
elif choice.lower() =="b":
    num_filter=int(input("Enter the number you want to stop the program at: "))
else:
    print("invalid choice")
    sys.exit()
num=orig_num
num_filter2=num_filter
sort=0
rev=0
while(num!=0):
    rev=rev*10+(num%10)
    num//=10
print(rev)
num=rev
num*=10
if choice.lower()=="a":
    if operation==1:
        while(num!=0):
            num//=10
            num_filter2=num_filter
            while(num_filter2!=0):
                sort=num_filter2%10
                if(num%10==num_filter2%10):
                    break
                num_filter2//=10    
            if num%10==sort:
                continue 
            if num!=0:
               print(num%10,end=" ")
    elif operation==2:
        num=rev*10
        while(num!=0):
            num//=10
            num_filter2=num_filter
            while(num_filter2!=0):
                sort=num_filter2%10
                if(num%10==num_filter2%10):
                    break
                num_filter2//=10    
            if num%10==sort:
                continue 
            if num!=0:
                print(num%10)       
elif choice.lower()=="b":
    num=rev 
    if operation==1:
        while(num!=0):
            if(num%10==num_filter):
                break
            print(num%10,end=" ")
            num//=10  
    elif operation==2:
        while(num!=0):
            if(num%10==num_filter):
                break
            print(num%10)
            num//=10    
else:
    if True:
        pass

    