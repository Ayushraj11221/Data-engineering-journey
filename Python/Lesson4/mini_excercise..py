print("====A mini program to manage student attendance====")
print()
bca_students = ("Aman rai","Ayush Raj","Simran kumari","Ravish kumar","Son goku","Kratos","Athena")
Age = [17,19,18,34,40,26,24]
Roll_no = [4,1,2,7,3,6,5]
temp_roll_no=(Roll_no.copy())
loop="y"
print("1. Display list of students.")
print("2. Display their information.")
print("3. Sort them by roll no.")
while(loop=="y"):
    choice = int(input("enter the operation you want to do: "))
    if choice==1:
        print(bca_students[:])
        loop=input("Do you want to run again? press (y) to continue \nand any other key to stop: ")
    elif choice==2:
        for i in range(0,7):
            print(f"Name: {bca_students[i]} , Roll: {Roll_no[i]} , Age: {Age[i]}")
        loop=input("Do you want to run again? press (y) to continue \nand any other key to stop: ")
    elif choice==3:
        for i in range(0,7):
            sort_index=Roll_no.index(i+1)
            print(bca_students[sort_index])
        loop=input("Do you want to run again? press (y) to continue \nand any other key to stop: ")
    else:
        print("invalid choice")
        break        
                
                
        

  
        