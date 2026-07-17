print("======Prime number identifier======")
print()
orignal_number=int(input("Enter your number to check if its prime or not: "))
temp_number=orignal_number
i=temp_number-1
for i in range(i,0,-1):
    if temp_number==0 or temp_number==1:
            print(f"{temp_number} is a prime number.")
                    break
                        elif temp_number%i==0:
                                break
                                if i>=2:
                                    print(f"{temp_number} is not a prime number.")
                                    else:
                                        print(f"{temp_number} is a prime number.")
                                        
        
        