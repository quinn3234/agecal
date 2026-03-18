age_input = input("Enter your age: ")

if not age_input.isdigit():
    print("Error: Age must be a positive whole number.")
else:
    age = int(age_input)


    if age <= 0 or age > 120:
        print("Error: The age entered is not realistic.")
    else:
        print("Age entered is valid.")

        
        if age % 2 == 0:
            print("Your age is EVEN.")
        else:
            print("Your age is ODD.")