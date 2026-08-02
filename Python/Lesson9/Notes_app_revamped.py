import os
def note_input():
    while True:
        new_line=input("Add line: ")
        file.write(f"\n{new_line}")
        stop=input("add another line(y/n): ")
        if stop.lower() =="y":
            continue
        elif stop.lower() == "n":
            break
        else:
            print("invalid choice")

while True :
    try:
        print("======simple notes app======")
        print("1. Add new note")
        print("2. View notes")
        print("3. update existing note")
        print("4. Remove notes")
        print("5. Display all notes")
        print("6. Exit\n")
        choice=int(input("Enter the operation: "))
    except ValueError:
        print("plz enter only in numbers from the above options.")
    else:
        if choice == 1:
            note_name=input("Enter the name of the note: ")
            with open(f"{note_name}.txt","w") as file:
                while True:
                    new_line=input("Add line: ")
                    file.write(f"{new_line}\n")
                    stop=input("add another line(y/n): ")
                    if stop.lower() =="y":
                        continue
                    elif stop.lower() == "n":
                        
                        break
                    else:
                        print("invalid choice")
        elif choice == 2:
            note_name=input("Enter note name: ")
            if os.path.exists(f"{note_name}.txt"):
                with open(f"{note_name}.txt","r") as file:
                    print(file.read())
            else:
                print("file does not exist")
        elif choice == 3:
            note_name=input("Enter the note name: ")
            if os.path.exists(f"{note_name}.txt"):
                with open(f"{note_name}.txt","a") as file:
                    note_input()
            else:
                proceed=input("the file does not exist make a new one\nor go back to main menu:(y/any key): ")
                if proceed.lower() == "y":
                    with open(f"{note_name}.txt","a") as file:
                        note_input()
                elif proceed.lower()!="y":
                    continue
        elif choice == 4:
            note_name=input("Enter the note name: ")
            if os.path.exists(f"{note_name}.txt"):
                os.remove(f"{note_name}.txt")
                print("File successfully removed")
            else:
                print("File does not exist") 
        elif choice == 5:
            for file in os.listdir():
                if file.endswith(".txt"):
                    print(file[:-4])
        elif choice == 6:
            break