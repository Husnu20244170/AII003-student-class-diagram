# Test Case for the Student Class

**Name:** Husnu Mert Onus  
**Course:** AII003 - Software Engineering

## Main test case

| Field | Description |
| --- | --- |
| Test case ID | TC01 |
| Title | Enroll a student in a course |
| Objective | Check that enrollment adds the course and updates total credits. |
| Method under test | `Student.enroll(course)` |
| Preconditions | A Student object exists with no enrolled courses and zero total credits. |
| Test data | Student: S001, Example Student, Engineering. Course: AII003, Software Engineering, 3 credits. |

### Steps

1. Create the Student object.
2. Create the Course object with 3 credits.
3. Call `student.enroll(course)`.
4. Check the course list, the number of courses, and `total_credits()`.

### Expected result

The course is in the student's course list. The list contains one course,
and the total number of credits is 3. No exception is raised.

### Actual result

The automated test passed: the course was present, the list length was 1,
and `total_credits()` returned 3.

**Status: PASS**

## Additional checks

| ID | Scenario | Expected result |
| --- | --- | --- |
| TC02 | Enroll in a second Course object with the same code | ValueError; course count and credits remain unchanged. |
| TC03 | Enroll in AII003 and AII302, then drop AII003 | Only AII302 remains, with 3 total credits. |
| TC04 | Try to drop MTH201 when only AII003 is enrolled | ValueError; AII003 and its 3 credits remain unchanged. |

These checks use a fresh student for each test. The tests cover enrollment,
duplicate enrollment, course removal, and an invalid removal request.
They do not test every method in the implementation.

## Run the tests

Place `test_student.py` in the same folder as the existing `student.py`.
Run this command from that folder:

```bash
python -m unittest -v test_student
```

Python's standard `unittest` module is used; no additional packages are needed.
