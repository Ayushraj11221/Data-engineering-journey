#file handling with write only file rests when program is ran again
file = open("world.txt",'w')
file.write("Hi guys\n")
file.write("I'm tired")
world=file.read()
print(world)
file.close()