from fastapi import FastAPI

app = FastAPI(title="Demo Service")


@app.get("/")
def root():
    return {"status": "ok", "service": "demo-app"}


@app.get("/health")
def health():
    return {"status": "healthy"}
