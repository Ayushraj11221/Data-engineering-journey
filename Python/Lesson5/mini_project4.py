employees = {
101: {
"name": "Ayush",
"department": "Data Engineer",
"salary": 50000
},
102: {
"name": "Rahul",
"department": "HR",
"salary": 35000
}
}
print("=====Employee manager=====\n")
while True:
    print("1. Show All Employees")
    print("2. Search Employee by id")
    print("3. Give Salary Raise")
    print("4. Add New Employee")
    print("5. Remove Employee")
    print("6. Exit")
    choice=int(input("Enter your operation choice: "))
    if choice==1:
        for emp_id,details in employees.items():
            print("employee id:",emp_id)
            for key,value  in details.items():
                print("    ",key,":",value)
    elif choice==2:
        emp_id=int(input("Enter the employee id: "))
        if emp_id in employees:
            emp=employees[emp_id]
            for key,value in emp.items():
                print(key,":",value)
        else:
            print("Employee does not exist")
    elif choice==3:
        emp_id=int(input("Enter the employee id: "))
        if emp_id in employees:
            hike=int(input("Enter the salary hike percentage: "))      
            emp=employees[emp_id]      
            employees[emp_id]["salary"]=((employees[emp_id]["salary"]*hike)/ 100)+employees[emp_id]["salary"]      
            print("Current employee details: ")      
            for key,value in emp.items():      
                print(key,":",value)      
        else:      
            print("Employee does not exist")      
    elif choice==4:      
        emp_id=int(input("Enter the new employee id: "))      
        if emp_id in employees:      
            new=input("The employee id already exists do you want to update existing? (y/n): ")      
            if new.lower()=="y":      
                name=input("Enter the new name: ")      
                department=input("Enter the new department:")      
                salary=int(input("Enter the new salary: "))      
                employees[emp_id].update({"name":name})      
                employees[emp_id].update({"department":department})      
                employees[emp_id].update({"salary":salary})      
                emp=employees[emp_id]      
                print("\nThe updated employee details:")      
                for key,value in emp.items():      
                    print("     ",key,":",value)      
            elif new.lower()!="y" and new.lower()!="n":      
                print("invalid choice")      
        else:      
            name=input("Enter the name: ")      
            department=input("Enter the department:")      
            salary=int(input("Enter the salary: "))      
            employees[emp_id] = {      
                "name":name,      
                "department":department,      
                "salary":salary      
            }      
            emp=employees[emp_id]      
            print("\nThe new employee details:")      
            for key,value in emp.items():      
                print("     ",key,":",value)      
    elif choice==5:      
        emp_id=int(input("Enter the employee id: "))      
        if emp_id in employees:      
            employees.pop(emp_id)      
            print("Modified dictionary: \n")      
            for emp,details in employees.items():      
                print(emp,":")      
                for key,value in details.items():      
                    print("     ",key,":",value)      
      
        else:      
            print(f"Employee with id:{emp_id}, does not exist")      
      
    elif choice==6:      
        break      
    else:      
        print("invalid choice try again")
    