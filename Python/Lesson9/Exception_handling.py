try:
    numerator=int(input("Enter the numerator: "))
    denominator=int(input("Enter the denominator: "))
    result=numerator/denominator
except ValueError:
    print("Invalid input.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Success!")
finally:
    print("Program finished.")