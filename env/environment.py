import uuid
from env.models import Observation, Action, StepResult
from env.tasks import TASKS
from env.graders import grade_response

class SupportEnv:

    def __init__(self, task_name="easy"):
        self.task_name = task_name
        self.task = TASKS[task_name]
        self.reset()

    def reset(self):
        self.ticket_id = str(uuid.uuid4())
        self.history = []
        self.done = False

        self.state = Observation(
            ticket_id=self.ticket_id,
            customer_message=self.task["input"],
            history=[],
            sentiment="neutral",
            status="open"
        )
        return self.state

    def step(self, action: Action):
        if self.done:
            return StepResult(observation=self.state, reward=0.0, done=True)
        
        self.state.history.append({
            "agent": action.reply,
            "action_type": action.action_type,
            "category": action.category
        })

        reward = grade_response(self.task, action, self.state)

        if action.action_type == "close":
            self.state.status = "resolved"
            self.done = True
        elif action.action_type == "escalate":
            self.state.status = "escalated"
            self.done = True

        self.state.history = self.history

        return StepResult(
            observation=self.state,
            reward=max(0.0, min(1.0, reward)),
            done=self.done
        )

    def get_state(self):
        return self.state