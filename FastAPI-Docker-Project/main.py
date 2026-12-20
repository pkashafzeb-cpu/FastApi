from fastapi import FastAPI

app = FastAPI(title="Student API")

@app.get("/")
def home():
    return {"message": "Welcome to Student API"}

@app.get("/students")
def get_students():
    return {
        "students": [
            {"id": 1, "name": "Ali"},
            {"id": 2, "name": "Sara"},
            {"id": 3, "name": "Ahmed"}
        ]
    }

@app.post("/students")
def add_student(name: str, student_id: int):
    return {
        "message": "Student added successfully",
        "id": student_id,
        "name": name
    }