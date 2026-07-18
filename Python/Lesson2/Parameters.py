#====Trying parameters in functions====
choice="y"
while(choice=="y"):
   name=input("Enter the Greeting reciever: ")
   def say_hello(name):
    print(F"Hello {name}!",end="-")
   def welcome():
    print("We welcome you to python")
   say_hello(name)
   welcome()
   choice=input("Do you wamt to add more greeting recievers? (y/n): ")
   if choice!="n":
    if choice!="y":
        print("invlid choice")
        break

