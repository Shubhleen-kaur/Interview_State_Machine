from states import Interview_state
from transitions import Transitions

class InterviewStateMachine():

    def __init__(self):
        self.current_state = Interview_state.INIT
        self.history = []

    def transitions(self, event):

        key = (self.current_state, event)

        if key not in Transitions:
            raise ValueError("Invalid transition")

        next_state = Transitions[key]

        self.history.append(
            {
                "from": self.current_state,
                "event": event,
                "to": next_state
            }
        )

        self.current_state = next_state

        return next_state