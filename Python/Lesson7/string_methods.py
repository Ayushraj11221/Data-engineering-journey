bca_students = {
    100:{
        "name": "Dhirubhai Ambani",
        "course": "Buisness",
        "subject": "Economics"
    }
}
def update_student(student_id,name,course,subject):
    bca_students[student_id].update({
        "name":name.title(),
        "course":course.upper(),
        "subject":subject.strip()
    })
while True:
    print("1. Show All bca_students")
    print("2. Add New student")
    print("3. Check if all students have the correct course")
    print("4. Exit")
    choice=int(input("Enter your operation: "))
    if choice==1:
        for student_id,details in bca_students.items():
            print(student_id)
            for key,value in details.items():
                print(key,":",value)
    elif choice==2:
        student_id=int(input("Enter the new student id you want to add: "))
        if student_id in bca_students:
            new=input("The student already exists do you want to update?(y/n): ")
            if new.lower()=="y":
                name=(input("Enter your name: "))
                course=(input("Enter your course: "))
                subject=(input("Enter your subject: "))
                update_student(student_id,name,course,subject)
            else:
                print("cancelled the request plz retry")
        else:
            name=(input("Enter your name: "))
            course=(input("Enter your course: "))
            subject=(input("Enter your subject: "))
            bca_students[student_id]={
                "name":name.title(),
                "course":course.upper(),
                "subject":subject.strip()
            }
    elif choice==3:
        course_check=input("Enter your course you want to check for all students")
        wrong_course=[]
        for student_id,details in bca_students.items():
            if bca_students[student_id]["course"]!=course_check.upper():
                wrong_course.append(student_id)
        print(f"The student id of students with wromg courses are: {wrong_course}")
    elif choice==4:
        break    
    else:
        print("Invalid choice try again")
            