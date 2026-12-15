# Task-list REST API (sample submission)

A sample solution to the Smart Resume Tracker "Task-list REST API" project
task, used to test the hidden-test grader end to end. Tasks are kept in memory.

## Run

```
pip install -r requirements.txt
flask --app app run
```

## Test

```
python -m pytest
```

## Endpoints

| Method | Path | Result |
|---|---|---|
| POST | /tasks | 201 with the new task; 400 if the title is missing or blank |
| GET | /tasks | 200 with all tasks |
| GET | /tasks/<id> | 200 with the task, or 404 |
| PATCH | /tasks/<id> | 200 with the updated task, or 404 |
| DELETE | /tasks/<id> | 204, or 404 |
