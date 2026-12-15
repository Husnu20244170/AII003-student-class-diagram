import json
import unittest
from http.client import HTTPConnection
from http.server import HTTPServer
from threading import Thread

from api import StudentAPI, students


class StudentAPITest(unittest.TestCase):
    def setUp(self):
        students.clear()
        self.server = HTTPServer(("127.0.0.1", 0), StudentAPI)
        Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def request(self, method, path, status, data=None):
        client = HTTPConnection(*self.server.server_address, timeout=5)
        try:
            body = json.dumps(data) if data else None
            client.request(method, path, body, {"Content-Type": "application/json"})
            response = client.getresponse()
            self.assertEqual(response.status, status)
            return json.loads(response.read())
        finally:
            client.close()

    def test_student_lifecycle(self):
        data = {"student_id": "S001", "name": "Ada", "department": "Engineering"}
        self.request("POST", "/students", 201, data)
        self.request("POST", "/students", 409, data)
        self.assertEqual(len(self.request("GET", "/students", 200)), 1)
        update = {"name": "Ada", "department": "Computer Science"}
        self.request("PUT", "/students/S001", 200, update)
        result = self.request("GET", "/students/S001", 200)
        self.assertEqual(result["department"], "Computer Science")
        self.request("DELETE", "/students/S001", 200)
        self.request("GET", "/students/S001", 404)
        self.assertEqual(self.request("GET", "/students", 200), [])

    def test_missing_fields(self):
        self.request("POST", "/students", 400, {"name": "Ada"})
