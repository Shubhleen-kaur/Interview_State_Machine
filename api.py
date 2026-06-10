from fastapi import FastAPI
from orchestrator import InterviewOrchestrator
from pydantic import BaseModel
app = FastAPI()
orchestrator = InterviewOrchestrator()

@app.get("/")
def home():
    return {"message": "Interview State Machine API Running"}

class EventRequest(BaseModel):
    event: str

# @app.post("/transition")
# def transition(request: EventRequest):
#
#     print("Received Event:", request.event)
#
#     next_state = orchestrator.process_event(request.event)
#
#     print("Returned State:", next_state)
#
#     return {
#         "next_state": next_state.value
#     }

@app.post("/transition")
def transition(request: EventRequest):

    next_state = orchestrator.process_event(request.event)

    return {
        "next_state": next_state.value
    }

  