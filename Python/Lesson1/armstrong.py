print("=====Armstrong nnumber identifier=====")
print()
oringnal_number=int(input("Enter your number: "))
temp_number=oringnal_number
result=0
power_count=0
while(temp_number!=0):
    temp_number//=10
    power_count+=1
temp_number=oringnal_number
while(temp_number!=0):
    result=result+((temp_number%10)**power_count)
    temp_number//=10
if result==oringnal_number:
    print(f"The given number {oringnal_number} is an armstrong number.")    
else:
    print(f"The given number {oringnal_number} is not an armstrong number.")



    

