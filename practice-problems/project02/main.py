"""
MEGA PROJECT 2: AUTO-REPLY AI CHATBOT
DESCRIPTION
This project automates the process of interacting with a chat application, specifically
designed to analyze chat history and generate humorous responses using OpenAI's
GPT-3.5-turbo model. The virtual assistant, named Naruto, is a character that roasts
people in a funny way, based on the chat history.

FEATURES
14. Automated Chat Interaction
15. Uses pyautogui to perform mouse and keyboard operations, interacting with the
chat application without manual intervention.
16. Chat History Analysis
17. Copies chat history from the chat application and analyzes it to determine if the last
message was sent by a specific user (e.g., "Rohan Das").
18. Humorous Response Generation
19. Integrates with OpenAI's GPT-3.5-turbo model to generate funny, roast-style
responses based on the analyzed chat history.
20. Clipboard Operations
21. Utilizes pyperclip to copy and paste text, facilitating the retrieval and insertion of
chat messages.
22. Uses pyautogui to perform mouse and keyboard operations, interacting with the
chat application without manual intervention.
23. Copies chat history from the chat application and analyzes it to determine if the last
message was sent by a specific user (e.g., "Rohan Das").
24. Humorous Response Generation
25. Integrates with OpenAI's GPT-3.5-turbo model to generate funny, roast-style
responses based on the analyzed chat history.

WORKFLOW
•
•
•
•
•
•
•

Initialization and Setup
Click on the Chrome icon to open the chat application.
Wait for a brief period to ensure the application is open and ready for interaction.
Chat History Retrieval
Periodically select and copy chat history by dragging the mouse over the chat
area and using the copy shortcut.
Retrieve the copied text from the clipboard.
Message Analysis


•
•
•
•
•
•
•
•
•
•
•
•
•
•

Analyze the copied chat history to check if the last message is from a specific
user (e.g., "Rohan Das").
If the last message is from the target user, send the chat history to OpenAI's
GPT-3.5-turbo to generate a humorous response.
Copy the generated response to the clipboard.
Send Response
Click on the chat input area and paste the generated response.
Press 'Enter' to send the response.
Wait for a brief period to ensure the application is open and ready for interaction.
Chat History Retrieval
Retrieve the copied text from the clipboard.
Message Analysis
Analyze the copied chat history to check if the last message is from a specific
user (e.g., "Rohan Das").
Generate Response
Copy the generated response to the clipboard.
Send Response

LIBRARIES USED
1. pyautogui: For automating mouse and keyboard interactions.
2. time: For adding delays between operations.
3. pyperclip: For clipboard operations.
4. openai: For interacting with OpenAI's GPT-3.5-turbo model.
"""

"""
PROJECT 2 – THE PERFECT GUESS
We are going to write a program that generates a random number and asks the user to
guess it.
If the player’s guess is higher than the actual number, the program displays “Lower
number please”. Similarly, if the user’s guess is too low, the program prints “higher
number please” When the user guesses the correct number, the program displays the
number of guesses the player used to arrive at the number.
Hint: Use the random module.
"""

import random

random_num = random.randint(1, 100)
guess_count = 0

user_guess = -1

while True:
    user_guess = int(input("Guess a number between 1 and 100: "))
    guess_count += 1

    if user_guess == random_num:
        break
    elif user_guess < random_num:
        print("Higher number please...")
    else:
        print("Lower number please...")

print("CORRECT GUESS!!!")
print(f"No. of attempts to guess {random_num}: {guess_count}")