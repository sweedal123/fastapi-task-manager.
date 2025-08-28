from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from .models import Task, User, Token
from .crud import read_from_db, store_to_db, read_users, store_users
from .auth import get_password_hash, verify_password, create_access_token, get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES


router = APIRouter()

# SignUp

@router.post("/auth/signup")
def signup(user: User):
    users = read_users()
    if any(u["username"] == user.username for u in users):
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed_password = get_password_hash(user.password)
    users.append({"username": user.username, "password": hashed_password})
    store_users(users)
    return {"msg": "User created successfully"}

#Login
@router.post("/auth/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    users = read_users()
    user = next((u for u in users if u["username"] == form_data.username), None)
    if not user or not verify_password(form_data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["username"]}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

def get_next_id(tasks):
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1

# Get all tasks 
@router.get("/tasks/")
def get_all_tasks(current_user: dict = Depends(get_current_user)):
    tasks = read_from_db()
    return {"tasks": tasks}

# Get one task
@router.get("/tasks/{task_id}")
def get_task(task_id: int, current_user: dict = Depends(get_current_user)):
    tasks = read_from_db()
    for t in tasks:
        if t["id"] == task_id:
            return {"task": t}
    raise HTTPException(status_code=404, detail="Task not found")

# Create new task 
@router.post("/tasks/")
def create_task(task: Task, current_user: dict = Depends(get_current_user)):
    tasks = read_from_db()
    task_data = task.model_dump()
    task_data["id"] = get_next_id(tasks)
    tasks.append(task_data)
    store_to_db(tasks)
    return {"created": task_data}

# Update task 
@router.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task, current_user: dict = Depends(get_current_user)):
    tasks = read_from_db()
    for idx, t in enumerate(tasks):
        if t["id"] == task_id:
            updated_task_data = updated_task.model_dump()
            updated_task_data["id"] = task_id
            tasks[idx] = updated_task_data
            store_to_db(tasks)
            return {"updated": updated_task_data}
    raise HTTPException(status_code=404, detail="Task not found")

# Mark task as completed 
@router.patch("/tasks/{task_id}/complete")
def mark_task_completed(task_id: int, current_user: dict = Depends(get_current_user)):
    tasks = read_from_db()
    for t in tasks:
        if t["id"] == task_id:
            t["completed"] = True
            store_to_db(tasks)
            return {"updated": t}
    raise HTTPException(status_code=404, detail="Task not found")

# Delete task 
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, current_user: dict = Depends(get_current_user)):
    tasks = read_from_db()
    for idx, t in enumerate(tasks):
        if t["id"] == task_id:
            deleted_task = tasks.pop(idx)
            store_to_db(tasks)
            return {"deleted": deleted_task}
    raise HTTPException(status_code=404, detail="Task not found")

# Search tasks 
@router.get("/tasks/search/")
def search_tasks(query: str, current_user: dict = Depends(get_current_user)):
    tasks = read_from_db()
    query = query.lower()
    results = [
        t for t in tasks
        if query in t["title"].lower() or (t.get("description") and query in t["description"].lower())
    ]
    return {"results": results}