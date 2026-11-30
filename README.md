# PracticePal: Your Personal Music Practice Tracker
A user-friendly way to track your practice sessions, with convenient goal keeping and practice logging features.

## The Problem:
As a pianist, I need to keep track of my practice habits, including when I practice, how long my sessions are, and what I practice. From my experience and that of others, it becomes disorganized to track everything in a traditional notebook, so it would be more convenient to have one area where everything can be logged and tracked. Words of motivation would be uplifting too, especially during times when I don't have the drive to begin practicing and persist. 

## How it works:
PracticePal is a Python terminal application that allows a user to log a practice session, set weekly goals, get motivated, and create and view a to-do list. Information entered by the user is stored in text files so it can be saved and viewed when the program is reopened.
![Music Practice Tracker Architecture Diagram](<docs/Architecture Diagram - CS 19300.drawio.png>)

## MVP Scope:
• logging practice sessions
    • logging repertoire, etudes, and finger exercises
• logging practice duration
• setting a weekly practice goal
• getting motivational quotes for practicing when encouragement is needed
• creating and viewing a to-do list with tasks saved in between each program run

## Tech Stack:
• language: Python 3
• Development environment: Visual Studio Code
• Version control: GitHub
• Data storage: text files for storing practice sessions, weekly goals, and to-do lists

## Instructions on running program:
Step 1: Clone the repository
    git clone https://github.com/satvi-m/music-practice-tracker
Step 2: Navigate into the project folder
    cd music-practice-tracker
Step 3: Run the program in your Terminal!
    python3 src/main.py
You will need python3 and Git installed.
Example execution:

    python3 src/main.py

    =================================================
    PracticePal: Your Music Practice Tracker ˖ ݁♬⋆.˚𝄞
    =================================================

    What would you like to do?
    1. Log a practice session
    2. Set a weekly practice goal
    3. Get some motivation!
    4. Create a to-do list
    5. View your to-do list
    6. Exit the program

    Enter your choice (1-6): 1

    --- Log a Practice Session ---
    Enter the date of the practice session (MM-DD-YYYY): 11-29-2026
    Enter the duration of the practice session (in minutes): 40
    Enter what you practiced during the session: Waltz in A Minor, measures 1-10
    Enter what you'd like to work on by the next sessions: Waltz in A Minor, measures 10-15
    Practice session logged successfully!

    What would you like to do?
    1. Log a practice session
    2. Set a weekly practice goal
    3. Get some motivation!
    4. Create a to-do list
    5. View your to-do list
    6. Exit the program

    Enter your choice (1-6): 6
    Thank you for using PracticePal! Goodbye!

## Roadmap:
- [x] Create the main menu and navigation withing the menu
- [x] Implement practice session logging
- [x] Implement logging specific practice categories
- [x] Allow user to set weekly practice goals
- [x] Implement a practice to-do list
- [x] Add motivational quotes
- [x] Save user information in text files
- [ ] Add practice statistics and visualizations
- [ ] Allow user to upload audio recordings 
- [ ] Develop a GUIg

## Demo:
https://youtu.be/xHiQSgvRLYg 
