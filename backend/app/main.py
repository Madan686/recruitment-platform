from fastapi import FastAPI

app = FastAPI(
    title="Recruitment Assessment Platform",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {"status": "ok"}
