# Create a list with three initial video games
games_list = ["game#1", "Game#2", "Game#3"]

# Ask the user to type a new game
new_game = input("Enter a new video game to add to the list: ")

# Add the user's game to the existing list
games_list.append(new_game)

print("\nYour updated game collection:")
# Loop through the list to print each game individually
for game in games_list:
    print("- " + game)
