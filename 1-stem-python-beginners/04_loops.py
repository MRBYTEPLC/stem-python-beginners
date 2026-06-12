# Ask the user for a number to generate its multiplication table
number = int(input("Enter a number for the times table: "))

print("Multiplication table for", number)

# Loop from 1 to 10 (range stops before 11)
for i in range(1, 11):
    result = number * i
    # Print the current step of the multiplication table
    print(number, "x", i, "=", result)
