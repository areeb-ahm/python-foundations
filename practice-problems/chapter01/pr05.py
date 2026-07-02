"""
Label the program written in problem 4 with comments.
"""

# Importing OS Module
import os

# Specifying path
path = "."

content = os.listdir(path)

# printing content
for item in content:
    print(item)