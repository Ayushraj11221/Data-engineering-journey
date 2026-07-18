#simple program to use with for loop
for i in range(1,11):
    print(i,end=" ")
print()    
for i in range(2,21,2):
    print(i,end=" ")
print()
for i in range(10,0,-1):
    print(i,end=" ")
print()
for i in range(1,20):
    if i%2 !=0:
       print(i,end=" ")
print()  
space="     "
print("      *")    
for i in range(1,6):
    print(space,end="")
    for j in range(0,i):
        print("*",end="")
        print("*",end="")
    print("*",end="")    
    space=(space[:-1])
    print()
print("POPPY","playtime",sep="-")