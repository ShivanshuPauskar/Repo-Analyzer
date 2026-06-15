from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from repo_analyzer import clone_repo

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend is working!"}

@app.post("/analyze")
def analyze(data: dict):
    repo_url = data["repo_url"]

    result = clone_repo(repo_url)

    return result