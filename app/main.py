from fastapi import FastAPI

app = FastAPI(title="Reco Serving MVP")

@app.get("/health")
def health():
    return {"status": "ok"}
