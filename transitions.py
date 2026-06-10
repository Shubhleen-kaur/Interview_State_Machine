from states import Interview_state

Transitions={
    (Interview_state.INIT,"start_interview"):Interview_state.ASK,
    (Interview_state.ASK,"question_asked"):Interview_state.LISTEN,
    (Interview_state.LISTEN, "answer_received"):Interview_state.EVALUATE,
 ( Interview_state.EVALUATE, "check_answer"):Interview_state.DECIDE,
    (Interview_state.DECIDE, "next_question"):Interview_state.ASK,
    (Interview_state.DECIDE, "interview_completed"):Interview_state.END
}
