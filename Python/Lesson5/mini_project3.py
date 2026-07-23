employee ={ 
"name": "Ayush",
"id": 101,
"department":"Junior engineer", 
"salary": 25000,
"city": "Siwan"
}
print("====Employee id Dictionary====")
while True:
    print("\n")
    print("1. Display Employee Details")
    print("2. Display All Keys")
    print("3. Display All Values")
    print("4. Search by Field")
    print("5. Give Salary Raise")
    print("6. Exit")
    choice=int(input("Enter your operation of choice: "))
    if choice==1:
        for key,value in employee.items():
            print(key,value,sep=":")
    elif choice==2:
        for key in employee.keys():
            print(key)
    elif choice==3:
        for value in employee.values():
            print(value)
    elif choice==4:
        field=input("Enter the field you want to search: ")
        print(f"The result to your requested field ({field}) is: ",employee.get(field,"field not found"))
    elif choice==5:
        hike=int(input("Enter the salary hike percentage: "))
        employee["salary"]=((employee["salary"]*hike)/ 100)+employee["salary"]
        print("Current dictionay: ")
        for key,value in employee.items():
            print(key,value,sep=":")
    elif choice==6:
        break
    else:
        print("invalid choice")
        break