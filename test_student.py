import unittest

from student import Course, Student


class TestStudent(unittest.TestCase):
    def setUp(self):
        self.student = Student("S001", "Example Student", "Engineering")
        self.course = Course("AII003", "Software Engineering", 3)

    def test_enroll_course(self):
        self.student.enroll(self.course)
        self.assertIn(self.course, self.student.courses)
        self.assertEqual(len(self.student.courses), 1)
        self.assertEqual(self.student.total_credits(), 3)

    def test_duplicate_enrollment(self):
        self.student.enroll(self.course)
        same_code = Course("AII003", "Software Engineering", 3)
        with self.assertRaises(ValueError):
            self.student.enroll(same_code)
        self.assertEqual(len(self.student.courses), 1)
        self.assertEqual(self.student.total_credits(), 3)

    def test_drop_course(self):
        other_course = Course("AII302", "Operating Systems", 3)
        self.student.enroll(self.course)
        self.student.enroll(other_course)
        self.student.drop("AII003")
        self.assertEqual(self.student.courses, [other_course])
        self.assertEqual(self.student.total_credits(), 3)

    def test_drop_unknown_course(self):
        self.student.enroll(self.course)
        with self.assertRaises(ValueError):
            self.student.drop("MTH201")
        self.assertEqual(self.student.courses, [self.course])
        self.assertEqual(self.student.total_credits(), 3)


if __name__ == "__main__":
    unittest.main()
