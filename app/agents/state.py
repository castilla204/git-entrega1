from __future__ import annotations

import operator
from typing import Annotated, TypedDict


class AgentState(TypedDict):
    question: str
    retrieved: list[dict]
    draft_answer: str
    critique: str
    grounded: bool
    final_answer: str
    trace: Annotated[list[dict], operator.add]
