import os
from openai import OpenAI
from env.environment import SupportEnv
from env.models import Action
from env.tasks import TASKS

API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-72B-Instruct")
HF_TOKEN = os.getenv("HF_TOKEN")

if HF_TOKEN is None:
    raise ValueError("HF_TOKEN environment variable is required")

client = OpenAI(
    base_url=API_BASE_URL,
    api_key=HF_TOKEN
)

def run_task(task_name):
    env = SupportEnv(task_name)

    print(f"[START] task={task_name} env=supportops model={MODEL_NAME}")

    obs = env.reset()
    rewards = []

    for step in range(1, 6):
        prompt = f"Customer: {obs.customer_message}\nHistory: {obs.history}"

        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
            )

            reply = response.choices[0].message.content.strip()

        except Exception:
            reply = "Error generating response"

        action = Action(
            reply=reply,
            action_type="respond",
            category="general"
        )

        result = env.step(action)
        rewards.append(result.reward)

        safe_action = reply.replace("\n", " ")[:120]

        print(
            f"[STEP] step={step} action={safe_action} "
            f"reward={result.reward:.2f} done={str(result.done).lower()} error=null"
        )

        if result.done:
            break

    raw_score = sum(rewards) / len(rewards) if rewards else 0.0
    score = max(0.01, min(0.99, (raw_score + 1) / 2))

    print(
        f"[END] success={str(score > 0.5).lower()} steps={step} "
        f"score={score:.2f} "
        f"rewards={','.join([f'{r:.2f}' for r in rewards])}"
    )

if __name__ == "__main__":
    for task_name in TASKS.keys():
        try:
            run_task(task_name)
        except Exception as e:
            print(
                f"[END] success=false steps=0 rewards=0.00"
            )
