from enum import Enum

class EnforcementAction(Enum):
    ALLOW = "ALLOW"
    BLOCK = "BLOCK"
    HUMAN_HANDOFF = "HUMAN_HANDOFF"
    SELF_REFLECT = "SELF_REFLECT"