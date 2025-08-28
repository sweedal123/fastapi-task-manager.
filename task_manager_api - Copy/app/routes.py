from fastapi import APIRouter, HTTPException 
from .models import Task 
from .crud import read_from_db, store_to_db 

router = APIRouter() 
@router.get("/tasks/") 
def get_all_tasks(skip: int = 0, limit: int = 10): 
    tasks = read_from_db() 
    return {"tasks": tasks[skip: skip+limit]} 

@router.get("/tasks/{task_id}") 
def get_task(task_id: int): 
    tasks = read_from_db() 
    if task_id < 0 or task_id >= len(tasks): 
        raise HTTPException(status_code=404, detail="Task not found") 
    return {"task": tasks[task_id]} 

@router.post("/tasks/") 
def create_task(task: Task): 
    tasks = read_from_db() 
    tasks.append(task.model_dump()) 
    store_to_db(tasks) 
    return {"created": task.model_dump()} 

@router.put("/tasks/{task_id}") 
def update_task(task_id: int, updated_task: Task): 
    tasks = read_from_db() 
    if task_id < 0 or task_id >= len(tasks): 
        raise HTTPException(status_code=404, detail="Task not found") 
    tasks[task_id] = updated_task.model_dump() 
    store_to_db(tasks) 
    return {"updated": tasks[task_id]} 

@router.patch("/tasks/{task_id}/complete") 
def mark_task_completed(task_id: int): 
    tasks = read_from_db() 
    if task_id < 0 or task_id >= len(tasks): 
        raise HTTPException(status_code=404, detail="Task not found") 
    tasks[task_id]["completed"] = True 
    store_to_db(tasks) 
    return {"updated": tasks[task_id]}

@router.delete("/tasks/{task_id}") 
def delete_task(task_id: int): 
    tasks = read_from_db() 
    if task_id < 0 or task_id >= len(tasks): 
        raise HTTPException(status_code=404, detail="Task not found") 
    deleted_task = tasks.pop(task_id) 
    store_to_db(tasks) 
    return {"deleted": deleted_task} 

@router.get("/tasks/search/") 
def search_tasks(query: str): 
    tasks = read_from_db() 
    results = [t for t in tasks if query.lower() in t["title"].lower()] 
    return {"results": results}