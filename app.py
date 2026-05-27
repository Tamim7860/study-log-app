import json
import os 

def get_number(prompt):
    try:
        number = int(input(prompt))
        return number 
    except:
        print("Invalid input. Please enter a number.")
        return None
    
name = input("What is your name? ")
topic = input("What did you study today? ")

minutes = get_number("How many minutes did you study? ")
difficulty = get_number ("How difficult was it from 1 to 5? ")

if minutes is None or difficulty is None:
    print("Study session was not saved because the input was invalid. ")
else:
    session = {
        "name": name,
        "topic": topic,
        "minutes": minutes,
        "difficulty": difficulty
    }
    if os.path.exists("study_log.json"):
        with open("study_log.json", "r") as file:
            study_log = json.load(file)
    else:
        study_log = []

    study_log.append(session)

    with open ("study_log.json", "w")as file:
        json.dump(study_log, file, indent=4)

    print("\nstudy seesion saved successfully.")

    if difficulty >= 4:
        print("This topic was difficult. Revise it again tomorrow.")
    elif difficulty==3:
        print("This topic was medium difficulty. Practise a few more examples.")
    else:
        print("Good progress. Continue to the next topic.")

    print("Total session saved:" , len(study_log))
        