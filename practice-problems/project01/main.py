"""
MEGA PROJECT 1: JARVIS - VOICE-ACTIVATED VIRTUAL ASSISTANT
Jarvis is a voice-activated virtual assistant designed to perform tasks such as web
browsing, playing music, fetching news, and responding to user queries using OpenAI's
GPT-3.5-turbo model.

FEATURES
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
•
•
•

Voice Recognition
Utilizes the speech_recognition library to listen for and recognize voice commands.
Activates upon detecting the wake word "Jarvis."
Text-to-Speech
Converts text to speech using pyttsx3 for local conversion.
Uses gTTS (Google Text-to-Speech) and pygame for playback.
Web Browsing.
Opens websites like Google, Facebook, YouTube, and LinkedIn based on voice
commands.
Music Playback
Interfaces with a musicLibrary module to play songs via web links.
News Fetching
Fetches and reads the latest news headlines using NewsAPI.
OpenAI Integration
Handles complex queries and generates responses using OpenAI's GPT-3.5-turbo.
Acts as a general virtual assistant similar to Alexa or Google Assistant.
Activates upon detecting the wake word "Jarvis."
Text-to-Speech

WORKFLOW
1. Initialization
2. Greets the user with "Initializing Jarvis...."
3. Wake Word Detection
4. Listens for the wake word "Jarvis."
5. Acknowledges activation by saying "Ya."
6. Command Processing.
7. Processes commands to determine actions such as opening a website, playing
music, fetching news, or generating a response via OpenAI.
8. Speech Output.
9. Provides responses using speak function with either pyttsx3 or gTTS.
10. Greets the user with "Initializing Jarvis...."
11. Wake Word Detection
12. Acknowledges activation by saying "Ya."

13. Processes commands to determine actions such as opening a website, playing
music, fetching news, or generating a response via OpenAI.

LIBRARIES USED
•
•
•
•
•
•
•
•
•

speech_recognition
webbrowser
pyttsx3
musicLibrary
requests
openai
gTTS
pygame
os
"""

"""
PROJECT 1: SNAKE, WATER, GUN GAME
We all have played snake, water gun game in our childhood. If you haven’t, google the
rules of this game and write a python program capable of playing this game with the
user.
"""

import random

# Score variables
score = 0
computerScore = 0

# Game logic loop
while True:
    # User entering choice
    choice = input("Enter your choice [S for snake, W for water, G for gun, E to exit game]: ").lower()

    # Checking for exit choice
    if choice == "e":
        break

    # Generating random integer for computer choice
    computerChoice = random.randint(1, 3)

    # Assigning choice characters to random generated integer number 
    if computerChoice == 1:
        computerChoice = "s"
    elif computerChoice == 2:
        computerChoice = "w"
    elif computerChoice == 3:
        computerChoice = "g"

    # Main game logic
    if choice == "s" and computerChoice == "s":
        print("Computer chose Snake.")
        print("Draw!")
    elif choice == "w" and computerChoice == "w":
        print("Computer chose Water.")
        print("Draw!")
    elif choice == "g" and computerChoice == "g":
        print("Computer chose Gun.")
        print("Draw!")
    elif choice == "s" and computerChoice == "w":
        print("Computer chose Water.")
        print("You win!")
        score += 1
    elif choice == "s" and computerChoice == "g":
        print("Computer chose Gun.")
        print("You lose!")
        computerScore += 1
    elif choice == "w" and computerChoice == "s":
        print("Computer chose Snake.")
        print("You lose!")
        computerScore += 1
    elif choice == "w" and computerChoice == "g":
        print("Computer chose Gun.")
        print("You win!")
        score += 1
    elif choice == "g" and computerChoice == "s":
        print("Computer chose Snake.")
        print("You win!")
        score += 1
    elif choice == "g" and computerChoice == "w":
        print("Computer chose Water.")
        print("You lose!")
        computerScore += 1
    else:
        print("Enter valid choice!")

# Printing game stats on finish
print("GAME FINISHED!")
print(f"Your score: {score} | Computer Score: {computerScore}")