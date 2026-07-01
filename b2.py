from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]


class StudentCreate(BaseModel):
    code: str
    name: str
    email: str
    age: int


# ====================== POST ======================
@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    # Kiểm tra trùng mã học viên
    for item in students:
        if item["code"] == student.code:
            raise HTTPException(
                status_code=400,
                detail="Mã học viên đã tồn tại"
            )

    new_student = {
        "id": len(students) + 1,
        "code": student.code,
        "name": student.name,
        "email": student.email,
        "age": student.age
    }

    students.append(new_student)

    return {
        "message": "Thêm học viên thành công",
        "data": new_student
    }


# ====================== GET ALL + SEARCH ======================
@app.get("/students")
def get_students(
    keyword: str = Query(None),
    min_age: int = Query(None),
    max_age: int = Query(None)
):
    result = students

    # Tìm theo tên, mã hoặc email
    if keyword:
        keyword = keyword.lower()
        result = [
            student for student in result
            if keyword in student["name"].lower()
            or keyword in student["code"].lower()
            or keyword in student["email"].lower()
        ]

    # Lọc theo tuổi tối thiểu
    if min_age is not None:
        result = [
            student for student in result
            if student["age"] >= min_age
        ]

    # Lọc theo tuổi tối đa
    if max_age is not None:
        result = [
            student for student in result
            if student["age"] <= max_age
        ]

    return {
        "message": "Lấy danh sách học viên thành công",
        "data": result
    }


# ====================== GET DETAIL ======================
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return {
                "message": "Tìm thấy học viên",
                "data": student
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )


# ====================== PUT ======================
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: StudentCreate):

    # Kiểm tra trùng mã học viên
    for item in students:
        if item["id"] != student_id and item["code"] == updated_student.code:
            raise HTTPException(
                status_code=400,
                detail="Mã học viên đã tồn tại"
            )

    # Cập nhật học viên
    for student in students:
        if student["id"] == student_id:
            student["code"] = updated_student.code
            student["name"] = updated_student.name
            student["email"] = updated_student.email
            student["age"] = updated_student.age

            return {
                "message": "Cập nhật học viên thành công",
                "data": student
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )


# ====================== DELETE ======================
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            deleted_student = student
            students.remove(student)

            return {
                "message": "Xóa học viên thành công",
                "data": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy học viên"
    )