import os
from openai import OpenAI
from env.environment import SupportEnv
from env.models import Action

API_KEY = os.getenv("HF_TOKEN")
API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-72B-Instruct")

client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)

def run_task(task_name):
    env = SupportEnv(task_name)

    print(f"[START] task={task_name} env=supportops model={MODEL_NAME}")

    obs = env.reset()
    rewards = []

    for step in range(1, 6):
        prompt = f"User issue: {obs.customer_message}"

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
        )

        reply = response.choices[0].message.content.strip()

        action = Action(
            reply=reply,
            action_type="respond",
            category="general"
        )

        result = env.step(action)

        rewards.append(result.reward)

        print(f"[STEP] step={step} action={reply} reward={result.reward:.2f} done={str(result.done).lower()} error=null")

        if result.done:
            break

    score = sum(rewards) / len(rewards) if rewards else 0.0

    print(f"[END] success={str(score>0.5).lower()} steps={step} score={score:.2f} rewards={','.join([f'{r:.2f}' for r in rewards])}")


if __name__ == "__main__":
    for t in ["easy", "medium", "hard"]:
        run_task(t)