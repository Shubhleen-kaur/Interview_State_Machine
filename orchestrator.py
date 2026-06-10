
from session_manager import Sessionmanager
from state_machine import InterviewStateMachine


class InterviewOrchestrator:

    def __init__(self):
        self.machine=InterviewStateMachine()
        self.session_manager=Sessionmanager()

    def process_event(self,event):
        print("Current State:", self.machine.current_state)
        print("Event:", event)
        next_state=self.machine.transitions(event)
        self.session_manager.savesession("session_001",
    self.machine.current_state,
    self.machine.history
)
        return next_state

    def get_current_state(self):
      return self.machine.current_state

    def get_history(self):
        return self.machine.history