def get_int_input(prompt):
    """
    Safely get an integer input from the user.
    Retries if non-integer input is provided.
    """
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.\n")
