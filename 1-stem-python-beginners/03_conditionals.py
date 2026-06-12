# Ask the user to input their age as an integer
age = int(input("How old are you? "))

# Check if the age is 18 or older
if age >= 18:
    # This runs if the condition is True
    print("You are an adult. You can drive!")
else:
    # This runs if the condition is False
    print("You are a minor. You cannot drive yet.")
