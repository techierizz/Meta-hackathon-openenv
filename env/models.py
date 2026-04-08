from pydantic import BaseModel
from typing import List, Optional

class Observation(BaseModel):
    ticket_id: str
    customer_message: str
    history: List[str]
    sentiment: str
    status: str  

class Action(BaseModel):
    reply: str
    action_type: str  
    category: str    

class StepResult(BaseModel):
    observation: Observation
    reward: float
    done: bool
    info: Optional[dict] = {}