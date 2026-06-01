import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from fastapi import FastAPI
from src.model.Token import Token
from src.useCase.postJson import write_json
from src.useCase.readJson import read_json
import uvicorn

files = "src/db/user.json"
db = {"token": None}
app = FastAPI()


@app.get("/users/api/token")
def get_token():
    data = read_json(files)
    return data

@app.post("/api/setToken")
def set_token(data: Token):
    db["token"] = data.token
    write_json(files, db)
    return {"status": "201"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)