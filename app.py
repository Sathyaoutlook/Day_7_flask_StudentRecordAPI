from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

students = []
student_id_counter = 1
valid_grades = {"A", "B", "C", "D"}

class StudentList(Resource):
    def post(self):
        global student_id_counter
        data = request.get_json()
        if data["grade"] not in valid_grades:
            return {"error": "Invalid grade"}, 400
        student = {"id": student_id_counter, "name": data["name"], "roll": data["roll"], "grade": data["grade"]}
        students.append(student)
        student_id_counter += 1
        return student, 201

class Student(Resource):
    def put(self, id):
        data = request.get_json()
        for student in students:
            if student["id"] == id:
                if data["grade"] not in valid_grades:
                    return {"error": "Invalid grade"}, 400
                student["name"] = data["name"]
                student["roll"] = data["roll"]
                student["grade"] = data["grade"]
                return student
        return {"error": "Student not found"}, 404

    def delete(self, id):
        global students
        students = [s for s in students if s["id"] != id]
        return {"message": "Student deleted"}

api.add_resource(StudentList, "/students")
api.add_resource(Student, "/students/<int:id>")

if __name__ == "__main__":
    app.run()