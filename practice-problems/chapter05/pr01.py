"""
Write a program to create a dictionary of Hindi words with values as their English
translation. Provide user with an option to look it up!
"""

dict = {
    "Sit": "Betho",
    "Talk": "Bolo",
    "Read": "Parho"
}

word = input("Enter word: ")

print(dict.get(word))