import Classes
import os
import sys

SM = Classes.SessionManager()


def take_operation_from_user():

    SM.load_sessions_from_json_to_list()

    print("Welcome to Study Tracker")
    print("1 - Create New Session")
    print("2 - List All Sessions")
    print("3 - Delete Session")
    print("4 - Analyze All Sessions")    
    print("5 - Exit")
    user_operation_choice = take_int_input("Select the action you want to take: ")

    match user_operation_choice:
        case 1:
            create_new_session()
        case 2:
            list_all_sessions()
        case 3:
            delete_session()
        case 4:
            analyze_sessions()
        case 5:
            close()


def take_int_input(prompt):
    while True:
        try:
            a = int(input(prompt))
            break
        except ValueError:
            print("Please write an number")
    return a


def create_new_session():
    session = Classes.Session(
        str(input("Name of the course studied: ")),
        str(input("The subject of the lesson being studied: ")),
        take_int_input("Study time (minutes): "),
        take_int_input("Number of questions solved: ")
    )
    SM.add_session(session)
    input_to_continue()
    

def list_all_sessions():
    SM.list_sessions()
    input_to_continue()


def delete_session():
    SM.list_sessions()
    SM.delete_session(int(take_int_input("The session number you wish to delete: ")))
    input_to_continue()


def analyze_sessions():
    score = 0
    for s in SM.sessions:
        score += s.session_score
    mean = round(score / len(SM.sessions),3)

    for i, s in enumerate(SM.sessions):
        if s.session_score > mean:
            print(f"Your {s.session_name}-{s.session_topic} assignment #{i} is ABOVE your overall speed average of {s.session_score} ({mean}). Your focus level is very good, don't break this pace!")
        elif s.session_score < mean:
            print(f"Your {s.session_name}-{s.session_topic} assignment #{i} is BELOW your overall speed average of {s.session_score} ({mean}). You may have weaknesses in {s.session_topic}.")
        else:
            print(f"Your {s.session_name}-{s.session_topic} assignment #{i} is PERFECTLY IN LINE with your overall speed average of {mean}. You are maintaining your standard performance.")

    input_to_continue()


def close():
    print("Thanks for using StudyTracker")
    print("See you...")
    sys.exit()


def input_to_continue():
    input("Press enter to continue")
    os.system('cls')


while True:
    take_operation_from_user()  