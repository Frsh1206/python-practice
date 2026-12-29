from fastapi import FastAPI

app = FastAPI()

members = [
    {"id": 1, "name": "小明", "level": 1},
    {"id": 2, "name": "阿華", "level": 2},
    {"id": 3, "name": "美美", "level": 3},
]

@app.get("/members")
def list_members():
    return members

@app.get("/members/{member_id}")
def get_member(member_id: int):
    for member in members:
        if member["id"] == member_id:
            return member