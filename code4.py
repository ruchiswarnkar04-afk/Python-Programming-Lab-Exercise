# Program to take user input and determine its datatype dynamically

# Take input from user (input is always taken as string)
user_input = input("Enter a value: ")

try:
    # Try integer
    value = int(user_input)
    print("Converted to Integer:", value)
    print("Data Type:", type(value))

except ValueError:
    try:
        # Try float
        value = float(user_input)
        print("Converted to Float:", value)
        print("Data Type:", type(value))

    except ValueError:
        # Check for boolean
        if user_input.lower() == "true":
            value = True
            print("Converted to Boolean:", value)
            print("Data Type:", type(value))

        elif user_input.lower() == "false":
            value = False
            print("Converted to Boolean:", value)
            print("Data Type:", type(value))

        else:
            # Default: string
            value = user_input
            print("Treated as String:", value)
            print("Data Type:", type(value))