from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Task & Expense Management API")

tasks = []
expenses = []
task_id = 1
expense_id = 1

class Task(BaseModel):
    title: str
    category: str
    status: str = "pending"

class Expense(BaseModel):
    title: str
    category: str
    amount: float
    month: str

@app.get("/")
def home():
    return {"message": "Task & Expense API Running"}

# --- TASKS ---
@app.post("/tasks")
def create_task(task: Task):
    global task_id
    new_task = {"id": task_id, **task.model_dump()}
    tasks.append(new_task)
    task_id += 1
    return new_task

@app.get("/tasks")
def get_tasks(category: Optional[str] = None, status: Optional[str] = None):
    result = tasks
    if category:
        result = [t for t in result if t["category"] == category]
    if status:
        result = [t for t in result if t["status"] == status]
    return result

# --- EXPENSES ---
@app.post("/expenses")
def create_expense(exp: Expense):
    global expense_id
    if exp.amount <= 0:
        return {"error": "Amount must be > 0"}
    new_exp = {"id": expense_id, **exp.model_dump()}
    expenses.append(new_exp)
    expense_id += 1
    return new_exp

@app.get("/expenses")
def get_expenses(category: Optional[str] = None):
    if category:
        return [e for e in expenses if e["category"] == category]
    return expenses

@app.get("/expenses/summary")
def summary(month: Optional[str] = None):
    result = expenses
    if month:
        result = [e for e in result if e["month"] == month]
    total = sum(e["amount"] for e in result)
    by_category = {}
    for e in result:
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
    return {"total": total, "by_category": by_category, "month": month}
