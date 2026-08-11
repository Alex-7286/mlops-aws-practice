from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "MLOps Practice",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
