#Started lesson 3 with lists
print("=====grouping program=====")
print()
choice="y"
games=[]
while(choice=="y"):
    games.append(input("#Enter your favorite game name one by one respectively to your \nranking from top to bottom:"))
    choice=input("If you want to add more games press y,press n \nto conclude your list:")
    if choice!="y" and choice!="n":
        print("invalid choice!")
        break
for j in range(0,len(games)):
    print(f"{j+1}.",games[j])  
print("The top game: ",games[0])  
print("the third game: ",games[2])
print("The last game: ",games[-1])