import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR,"DataFile.json")



class Session:
    def __init__(self, session_name, session_topic, session_study_time, session_solved_questions_number):
        self.session_name = session_name
        self.session_topic = session_topic
        self.session_study_time = session_study_time
        self.session_solved_questions_number = session_solved_questions_number

    @property
    def session_score(self):
        return round((self.session_solved_questions_number / self.session_study_time),3)

    @property
    def study_time(self):
        return self._study_time

    @study_time.setter
    def study_time(self, study_time):
        if study_time < 0:
            print("Study time cannot be negative. Setting study time to 0.")
            self._study_time = 0
        else:
            self._study_time = study_time
    


class SessionManager:
    def __init__(self):
        self.sessions = []


    def load_sessions_from_json_to_list(self):
        with open(DATA_FILE,"r",encoding="utf-8") as f:
            raw_data_list = json.load(f)
            self.sessions = [Session(**d)for d in raw_data_list]
        

    def save_sessions_from_list_to_json(self):
        x = [vars(y) for y in self.sessions]
        with open(DATA_FILE,"w",encoding="utf-8") as f:
            json.dump(x,f,indent=4,ensure_ascii=False)


    def list_sessions(self):
        self.load_sessions_from_json_to_list()
        for index, s in enumerate(self.sessions):
            session_name=s.session_name
            session_topic=s.session_topic
            session_study_time=s.session_study_time
            session_solved_questions_number=s.session_solved_questions_number
            print(f"{index} - Session Name: {session_name}, Session Topic: {session_topic}, Study Time: {session_study_time}, Solved Questions Number: {session_solved_questions_number}")


    def add_session(self, session):
        self.sessions.append(session)
        self.save_sessions_from_list_to_json()


    def delete_session(self,index):
        self.sessions.pop(index)
        self.save_sessions_from_list_to_json()
    


