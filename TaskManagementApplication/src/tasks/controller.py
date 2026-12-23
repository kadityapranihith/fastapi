from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException
def create_task(body: TaskSchema, db: Session):
    data=body.model_dump()
    new_task=TaskModel(title=data["title"],
                       description=data["description"],
                       is_completed= data["is_completed"]
                       )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def show_tasks(db: Session):
    data=db.query(TaskModel).all()
    return data


def get_task_by_id(id: int, db: Session):
    data=db.query(TaskModel).get(id)
    if not data:
        raise HTTPException(404, detail="id not found")

    return data
def delete_task(id: int, db: Session):
    data=db.query(TaskModel).get(id)
    if data:
        db.delete(data)
        db.commit()
        return None

    else:
        raise HTTPException(404, detail="id not found")

def update_task(id: int, body: TaskSchema, db: Session):
    data=db.query(TaskModel).get(id)
    if not data:
        raise HTTPException(404, detail="id not found")
    data.title= body.title
    data.description=body.description
    data.is_completed=body.is_completed
    db.commit()
    db.refresh(data)
    return data
