print("========Basic Calculator========")
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))

print(" 1. Addition")
print(" 2. Substraction")
print(" 3. Multiplication")
print(" 4. Division")
print(" 5. Integer division")
print(" 6. Modulous")
print(" 7. Exponent")
print(" 8. Compare")

choice=int(input("Enter your choice :"))
if choice==1 :
   print("Additon: ",num1+num2)
elif choice==2 :
   print("substraction: ",num1-num2)
elif choice==3 :
   print("Multiplication: ",num1*num2)
elif choice==4 :
   print("Division: ",num1/num2)
elif choice==5 :
   print("Integer Division: ",num1//num2)
elif choice==6 :
    if num2==0 :
        print("Don't use zero as denominator")
    else:
       print("modulous: ",num1%num2)
elif choice==7 :
   print("Exponent: ",num1**num2)
elif choice==8:
    if num1>num2 :
        print(f"value: {num1} is greater than value: {num2}")
    elif num1<num2 :
        print(f"value: {num2} is greater than value: {num1}")
    else:
        print("both values are equal")
else :
 print(f"the course is    :{course}")



