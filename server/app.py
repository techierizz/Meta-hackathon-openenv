from fastapi import FastAPI
from env.environment import SupportEnv
from env.models import Action
import uvicorn
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="server/static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    with open("server/static/index.html") as f:
        return f.read()
        

@app.get("/info")
def info():
    return {
        "message": "SupportOps OpenEnv API is running 🚀",
        "endpoints": {
            "reset": "POST /reset",
            "step": "POST /step",
            "state": "GET /state"
        }
    }

env = SupportEnv("easy")

@app.post("/reset")
def reset():
    obs = env.reset()
    return {"observation": obs.dict()}

@app.post("/step")
def step(action: Action):
    result = env.step(action)
    return {
        "observation": result.observation.dict(),
        "reward": result.reward,
        "done": result.done
    }

@app.get("/state")
def state():
    return env.get_state().dict()


def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()