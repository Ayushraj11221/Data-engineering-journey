print("======Palindrome checker======")
print()
number=int(input("Enter your number you want to check: "))
num1=number
rev=0
while(num1!=0):
   rev=rev*10+(num1%10)
   num1//=10
if (number==rev):
    print(f"The number {number} is palindrome")
else:
    print(f"The number {number} is not palindrome")