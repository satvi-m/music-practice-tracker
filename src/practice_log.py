def log_practice_session():
    
    # Logs a practice session by prompting the user for details and saving them to a file.
    
    print("\n--- Log a Practice Session ---")

    menu = """
        What would you like to do?
        1. Log repertoire
        2. Log etude
        3. Log finger exercise
        4. Log practice duration
        5. Return to main menu
        """
    print(menu)
    choice = input("Enter your choice (1-5): ")

    rep_list = []
    etude_list = []
    finger_exercise_list = []
    duration = None
    date = None
    # handling the user's choice and prompting for the appropriate details based on their selection
    while choice != "5":
        if choice in ["1", "2", "3"] and date is None: # checking if the user has logged the date of the practice session before prompting for the repertoire, etude, or finger exercise
            date = input("Enter the date of the practice session (MM-DD-YYYY): ")
        if choice == "1":
            repertoire = input("Enter the repertoire you practiced during the session: ")
            rep_list.append(repertoire) # prompting the user to enter the repertoire they practiced during the session and appending it to the rep_list
        elif choice == "2":
            etudes = input("Enter the etudes you practiced during the session: ")
            etude_list.append(etudes) # prompting the user to enter the etudes they practiced during the session and appending it to the etude_list
        elif choice == "3":
            finger_exercises = input("Enter the finger exercises you practiced during the session: ")
            finger_exercise_list.append(finger_exercises) # prompting the user to enter the finger exercises they practiced during the session and appending it to the finger_exercise_list
        elif choice == "4":
            if rep_list == [] and etude_list == [] and finger_exercise_list == []: # checking if the user has logged at least one repertoire, etude, or finger exercise before prompting for the practice duration
                print("You must log at least one repertoire, etude, or finger exercise before logging the practice duration.")
            else:
                duration = int(input("Enter the duration of the practice session (in minutes): "))
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")
        
        print(menu)
        choice = input("Enter your choice (1-5): ")

    # checking if the user has logged at least one repertoire, etude, or finger exercise and the practice duration before saving the practice session details to a file
    # if the user tries to log a practice session without logging at least one repertoire, etude, or finger exercise and the practice duration, the program will not save the practice session details to practice_log.txt
    if (rep_list or etude_list or finger_exercise_list) and duration is not None:
    # Saving the practice session details to a file using "a" mode to append to the file and save the details of each practice session on a new line
        with open("practice_log.txt", "a") as file:
            file.write(f"Date: {date}, Duration: {duration} minutes, Repertoire: {', '.join(rep_list)}, Etudes: {', '.join(etude_list)}, Finger Exercises: {', '.join(finger_exercise_list)}\n")
        print("Practice session logged successfully!\n")


