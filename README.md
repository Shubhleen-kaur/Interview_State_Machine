# Interview State Machine

## Overview

This project implements a deterministic Interview State Machine to manage the flow of an AI-powered interview system. The state machine ensures that interview stages follow a predefined sequence and prevents invalid transitions between states.

The project was developed as part of **Phase 3 – Core Engine**.

---

## Objective

* Control the complete interview flow deterministically.
* Prevent chaotic or invalid transitions between interview stages.
* Maintain the current interview state and transition history.
* Expose functionality through a FastAPI endpoint.
* Validate behavior through unit tests.

---

## States

The interview process consists of the following states:

* INIT
* ASK
* LISTEN
* EVALUATE
* DECIDE
* END

---

## State Diagram

Refer to the attached state diagram image:
![State Diagram](State%20Diagram.png)
---

## Transition Flow

INIT → ASK → LISTEN → EVALUATE → DECIDE

From DECIDE:

* next_question → ASK
* interview_completed → END

---

## Transition Table

| Current State | Event               | Next State |
| ------------- | ------------------- | ---------- |
| INIT          | start_interview     | ASK        |
| ASK           | question_asked      | LISTEN     |
| LISTEN        | answer_received     | EVALUATE   |
| EVALUATE      | check_answer        | DECIDE     |
| DECIDE        | next_question       | ASK        |
| DECIDE        | interview_completed | END        |

---

## Project Structure

```text
Interview State Machine/
│
├── api.py
├── orchestrator.py
├── session_manager.py
├── state_machine.py
├── states.py
├── transitions.py
├── test_state_machine.py
├── session.json
├── requirements.txt
├── README.md
└── state_diagram.png
```

---

## API Endpoint

### POST /transition

Processes an interview event and returns the next state.

### Sample Request

```json
{
  "event": "start_interview"
}
```

### Sample Response

```json
{
  "next_state": "ASK"
}
```

---

## Error Handling

Invalid transitions are prevented by the state machine.

Example:

```json
{
  "event": "answer_received"
}
```

while in INIT state returns:

```json
{
  "error": "Invalid transition"
}
```

---

## Session Management

The project stores:

* Current State
* Transition History
* Session ID

inside a JSON session file for persistence.

---

## Running the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start FastAPI Server

```bash
uvicorn api:app --reload
```

### Open Swagger UI

```text
http://127.0.0.1:8000/docs
```

---

## Running Tests

Execute:

```bash
pytest
```

Result:

```text
5 passed
```

---

## Features Implemented

* State Machine Architecture
* Explicit Transition Rules
* History Tracking
* Session Persistence
* FastAPI Integration
* Invalid Transition Handling
* Unit Testing
* Swagger API Testing

---

## Author

Shubhleen Kaur
