#Add one new game with add().
#Create a set of your favorite games.
#Remove one game with remove().
#Try removing a game that doesn't exist using discard().
#Use pop().
#Print the set after each operation.
games={"Hollow knight","Sekiro","Sekiro","Sekiro","Ben 10 alien force","God of war 3"}
games.add("Tomb raider")
print(games)
games.remove("Sekiro")
print(games)
games.discard("Teenage mutant ninja turtules")
print(games)
games.pop()
print(games)