import json

class Sessionmanager():

    def __init__(self):
        pass

    def savesession(self,session_id,current_state,history):
        data={
            "session_id": session_id,
        "current_state":current_state.value,
        "history":history
        }
        with open("session.json","w")as file:
         json.dump(data,file)
         print("Session saved successfully")

    def loadsessions(self):
        with open("session.json","r")as file:
           data= json.load(file)
           return data