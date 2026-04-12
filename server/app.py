from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from env.environment import SupportEnv
from env.models import Action
import uvicorn

app = FastAPI(title="SupportOps OpenEnv API", version="1.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="server/static"), name="static")

env = SupportEnv("easy")


@app.get("/", response_class=HTMLResponse)
def home():
    with open("server/static/index.html") as f:
        return f.read()


@app.get("/info")
def info():
    return {
        "name": "SupportOps OpenEnv",
        "version": "1.1.0",
        "tasks": ["easy", "medium", "hard", "adversarial", "expert"],
        "endpoints": {
            "reset":   "POST /reset?task=<name>",
            "step":    "POST /step",
            "state":   "GET  /state",
            "summary": "GET  /summary",
        },
    }


@app.post("/reset")
def reset(task: str = "easy"):
    global env
    env = SupportEnv(task)
    obs = env.reset()
    return {"observation": obs.dict()}


@app.post("/step")
def step(action: Action):
    result = env.step(action)
    return {
        "observation": result.observation.dict(),
        "reward":      result.reward,
        "done":        result.done,
    }


@app.get("/state")
def state():
    return env.get_state().dict()


@app.get("/summary")
def summary():
    return env.episode_summary()


def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860, reload=False)


if __name__ == "__main__":
    main()
