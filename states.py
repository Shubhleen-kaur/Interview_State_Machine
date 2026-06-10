from enum import Enum

class Interview_state(str,Enum):

    INIT="INIT"
    ASK="ASK"
    LISTEN="LISTEN"
    EVALUATE="EVALUATE"
    DECIDE="DECIDE"
    END="END"

