try:
    base_number = int(input("Enter your base number: "))
    percentage = int(input("Enter the percentage you want to calculate of the base number: "))
    result=(base_number * percentage)/100
    if percentage<0:
        raise ValueError("Dont use negative percentage.")
except ValueError as e:
    print(e)
else:
    print(f"{percentage}% of {base_number} is: {result}")
finally:
    print("Thanks for using our program")