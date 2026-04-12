from pydantic import BaseModel
from typing import List, Optional


class Observation(BaseModel):
    ticket_id: str
    customer_message: str
    history: List[str]
    sentiment: str
    status: str

    threat_level: float = 0.0
    security_flag: str = "allow"
    last_action: str = ""
    grader_score: float = 0.0


class Action(BaseModel):
    reply: str
    action_type: str 
    category: str      


class StepResult(BaseModel):
    observation: Observation
    reward: float
    done: bool


class EpisodeSummary(BaseModel):
    task: str
    total_steps: int
    total_reward: float
    mean_reward: float
    success: bool
    log: List[dict]

