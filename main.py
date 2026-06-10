from orchestrator import InterviewOrchestrator
from state_machine import InterviewStateMachine
from session_manager import Sessionmanager

machine = InterviewStateMachine()

print("Current State:", machine.current_state)

#next_state = machine.transitions("start_interview")
#next_state = machine.transitions("question_asked")
#next_state = machine.transitions("answer_received")
#next_state = machine.transitions("check_answer")
#next_state = machine.transitions("next_question")
#next_state = machine.transitions("interview_completed")

#print("Next State:", next_state)
orchestrator=InterviewOrchestrator()
orchestrator.process_event("start_interview")
orchestrator.process_event("question_asked")
orchestrator.process_event("answer_received")

print("Current State After Transition:", orchestrator.get_current_state())

print("History:", orchestrator.get_history())

session_manager=Sessionmanager()
session_data=session_manager.loadsessions()

print(session_data["current_state"])
