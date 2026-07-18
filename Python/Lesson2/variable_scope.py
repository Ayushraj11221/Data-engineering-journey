name = "Ayush"

def greet():
    name = "Rohan"
        print(name)

        greet()
        print(name)
#function Prints the local variable and has noting to do with the global one
x = 10

def test():
    x = 20
        print(x)

        test()
        print(x)