#====Using default parameters to avoid empty output====
def greet(name = "Ayush",country = "India"):
    print(f"My name is: {name},I am from: {country}")
name1 = input("Enter your name: ")
if name1 != "":
    name=name1
country1 = input("Enter your country's name: ")
if country1 != "":
    country=country1
if name1 != "" and country1 != "":
    greet(name,country)
elif name1 != "" and country1 == "":
    greet(name)
elif name1=="" and country1 != "":
    greet(country=country1)
else:
    greet()