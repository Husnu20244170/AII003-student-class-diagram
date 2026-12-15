import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer

from student import Student


students = {}


def student_info(student):
    return {
        "student_id": student.student_id,
        "name": student.name,
        "department": student.department,
        "total_credits": student.total_credits(),
    }


class StudentAPI(BaseHTTPRequestHandler):
    def reply(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_fields(self, fields):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 8192:
                raise ValueError
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError
            for key in fields:
                if not isinstance(data.get(key), str) or not data[key].strip():
                    raise ValueError
                data[key] = data[key].strip()
            return data
        except ValueError:
            self.reply(400, {"error": "Expected JSON with " + ", ".join(fields)})

    def find_student(self):
        student = students.get(self.path.split("/")[-1])
        if not re.fullmatch(r"/students/[A-Za-z0-9_-]+", self.path) or not student:
            self.reply(404, {"error": "Student not found"})
            return None
        return student

    def do_GET(self):
        if self.path == "/students":
            return self.reply(200, [student_info(s) for s in students.values()])
        student = self.find_student()
        if student:
            self.reply(200, student_info(student))

    def do_POST(self):
        if self.path != "/students":
            return self.reply(404, {"error": "Use /students"})
        data = self.read_fields(["student_id", "name", "department"])
        if not data:
            return
        sid = data["student_id"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+", sid):
            return self.reply(400, {"error": "Invalid student ID"})
        if sid in students:
            return self.reply(409, {"error": "Student already exists"})
        students[sid] = Student(sid, data["name"], data["department"])
        self.reply(201, student_info(students[sid]))

    def do_PUT(self):
        student = self.find_student()
        if student:
            data = self.read_fields(["name", "department"])
            if data:
                student.name = data["name"]
                student.department = data["department"]
                self.reply(200, student_info(student))

    def do_DELETE(self):
        student = self.find_student()
        if student:
            del students[student.student_id]
            self.reply(200, {"message": "Student deleted"})


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8000), StudentAPI) as server:
        print("Open http://127.0.0.1:8000/students")
        server.serve_forever()
