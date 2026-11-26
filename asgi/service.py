from fastapi import FastAPI as F
api=F()
@api.get("/")
def home():
    return {"status":"ok"}
