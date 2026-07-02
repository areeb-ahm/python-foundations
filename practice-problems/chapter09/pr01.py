"""
Write a program to read the text from a given file ‘poems.txt’ and find out
whether it contains the word ‘twinkle’.
"""

with open("poems.txt") as f:
    content = f.read()
    
    if "twinkle" in content.lower():
        print("File contains the word 'Twinkle.'")
    else:
        print("File does not contain the word 'Twinkle.'")