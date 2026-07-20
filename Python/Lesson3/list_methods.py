#====practicing list methods====
fruits = ["Apple", "Banana", "Mango", "Banana", "Orange", "Banana"]
print(fruits.index("Mango"))#shows the index of the value
print(fruits.count("Banana"))#shows the number of apearemce of the value
fruits.insert(0,"Big Mango")
print(fruits[:])
fruits.append("Small Mango")
print(fruits[:])
fruits.remove("Banana")
print(fruits[:])
fruits.pop(3)
print(fruits[:])