
import pytest
from state_machine import InterviewStateMachine
from states import Interview_state

def test_start_interview():
  machine = InterviewStateMachine()
  machine.transitions("start_interview")
  assert machine.current_state == Interview_state.ASK

def test_ask():
   machine=InterviewStateMachine()
   machine.transitions("start_interview")
   machine.transitions("question_asked")
   assert machine.current_state==Interview_state.LISTEN


def test_receive():
   machine=InterviewStateMachine()
   machine.transitions("start_interview")
   machine.transitions("question_asked")
   machine.transitions("answer_received")
   assert machine.current_state==Interview_state.EVALUATE

def test_invalid_transition():
    machine = InterviewStateMachine()
    with pytest.raises(ValueError):
        machine.transitions("answer_received")

def test_history():
  machine = InterviewStateMachine()
  machine.transitions("start_interview")
  assert len(machine.history) == 1
  machine.transitions("question_asked")
  assert len(machine.history) == 2
  machine.transitions("answer_received")
  assert len(machine.history) == 3
  machine.transitions("check_answer")
  assert len(machine.history) == 4
