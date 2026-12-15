# AII003 – Student API

Hüsnü Mert Onuş – 20244170

Run `python api.py` from the folder containing `student.py`. Only Python 3 is needed.
Open http://127.0.0.1:8000/students in a browser to see the list. It starts empty.
The API keeps Student objects in memory until the server stops. Use sample data only.

| Method | Path | Action |
|---|---|---|
| POST | /students | Create a Student object |
| GET | /students | List students |
| GET | /students/S001 | Find a student by ID |
| PUT | /students/S001 | Update the name and department, keeping courses and ID |
| DELETE | /students/S001 | Remove the student |

## Try it in a second PowerShell window

```powershell
$url = 'http://127.0.0.1:8000/students'
Invoke-RestMethod -Method Post -Uri $url -ContentType 'application/json' -Body '{"student_id":"S001","name":"Ada","department":"Engineering"}'
Invoke-RestMethod -Method Get -Uri "$url/S001"
Invoke-RestMethod -Method Put -Uri "$url/S001" -ContentType 'application/json' -Body '{"name":"Ada","department":"Computer Science"}'
Invoke-RestMethod -Method Delete -Uri "$url/S001"
Invoke-RestMethod -Method Get -Uri $url
```

POST returns 201. Successful reads, updates and deletions return 200. Missing fields return 400, unknown students return 404 and duplicate IDs return 409.

Run `python -m unittest -v` to test the class and the API. The tests start their own local server.
