from fastapi import FastAPI
app = FastAPI(title="LibraryDesk")
@app.get("/health")
def health():
    return {"status":"ok"}

