import random
from database import students

random.seed(42)

student_data = []

for i in range(500):
    study_hours = random.randint(0, 10)
    attendance = random.randint(30, 100)
    previous_score = random.randint(20, 100)

    final_score = (
        study_hours * 4
        + attendance * 0.3
        + previous_score * 0.4
        + random.randint(-10, 10)
    )

    if final_score >= 60:
        result = 1
    else:
        result = 0

    student = {
        "student_id": i + 1,
        "study_hours": study_hours,
        "attendance": attendance,
        "previous_score": previous_score,
        "result": result
    }

    student_data.append(student)

students.delete_many({})
students.insert_many(student_data)

students.create_index("student_id", unique=True)

print("Student data inserted successfully!")
print("Total students:", students.count_documents({}))
print("Passed students:", students.count_documents({"result": 1}))
print("Failed students:", students.count_documents({"result": 0}))