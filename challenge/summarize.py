#!/usr/bin/python3

import json

# Read the JSON file
with open("data.json", "r") as file:
    data = json.load(file)

    """  
    Task 6: Kloe
    Summarize Users by Username Initial  
    Write a function that creates a dictionary mapping first letters of  
    usernames (from data[i]["username"]) to a list of names of users starting 
    with that letter (e.g., 'B': ['Bret', 'Brandon']).
    """    

def group_users_by_first_letter(data):

    # Initialize an empty dictionary to store the results
    result = {}

    # Loop through each user in the data
    for user in data:
        username = user["username"]
        # Get the first character of the username and convert to uppercase
        first_letter = username[0].upper()

        # Check if this letter already exists as a key in the result dictionary
        if first_letter not in result:
            result[first_letter] = []

        # Append the user's name to the list corresponding to this first letter
        result[first_letter].append(user["name"])

    return result

# Call the function with the loaded data and store the result
result = group_users_by_first_letter(data)

if __name__ == "__main__":

  print("Users grouped by first letter of their username:\n")
# Loop through each letter in the result dictionary and print it with its users
  for letter in result:
    print(f"{letter} : {result[letter]}")