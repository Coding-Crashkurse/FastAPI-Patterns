"""bad app."""

from fastapi import FastAPI, HTTPException, Request

app = FastAPI()

db = {}
next_id = 1


@app.post("/users")
async def create_user(request: Request):
    global next_id

    body = await request.json()
    username = body.get("username")
    email = body.get("email")

    if not username or not email:
        raise HTTPException(status_code=400, detail="missing fields")

    for u in db.values():
        if u["username"] == username:
            raise HTTPException(status_code=409, detail="already exists")

    user = {
        "id": next_id,
        "username": username,
        "email": email,
    }
    db[next_id] = user
    next_id += 1

    return user


@app.get("/users")
def get_users():
    return list(db.values())


@app.get("/users/{user_id}")
def get_user(user_id):
    user_id = int(user_id)
    if user_id not in db:
        raise HTTPException(status_code=404, detail="not found")
    return db[user_id]


@app.put("/users/{user_id}")
async def update_user(user_id, request: Request):
    user_id = int(user_id)
    if user_id not in db:
        raise HTTPException(status_code=404, detail="not found")

    body = await request.json()
    username = body.get("username")
    email = body.get("email")

    if not username or not email:
        raise HTTPException(status_code=400, detail="missing fields")

    for u in db.values():
        if u["username"] == username and u["id"] != user_id:
            raise HTTPException(status_code=409, detail="already exists")

    db[user_id]["username"] = username
    db[user_id]["email"] = email

    return db[user_id]