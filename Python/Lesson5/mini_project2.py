student={
    "name": "Ayush",
    "course": "BCA",
    "fee_status": "paid"    
}
print("1. Display Student Information")
print("2. Update Fee Status")
print("3. Search for a field")
print("4. Exit")
program_status=1
while(program_status==1):
    choice=int(input("Enter your choice of operation: "))
    if choice==1:
       print(student)
    elif choice==2:
        print("Choose a status to update to:\n1. pending.\n2. Paid")
        status=int(input("Enter your choice: "))
        print(status)
        if status==1:
            student["fee_status"]="pending"
            print(f"The fee status has been updated to : {student["fee_status"]}")
        elif status==2:
            student["fee_status"]="paid"
            print(f"The fee status has been updated to : {student["fee_status"]}")
        else:
            print(status)
            print("invalid choice")    
        print("Current dictionay: ")
        for key,value in student.items():
            print(key,value,sep=":")
    elif choice==3:
        query=input("Enter the field you want to see: ")
        print(student.get(query,"field not found"))
    elif choice==4:
        break
    else:
        print("invalid input")
