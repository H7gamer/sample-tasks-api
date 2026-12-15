from flask import Flask, jsonify, request, abort
app = Flask(__name__)
TASKS = {}
NEXT = [1]

@app.post("/tasks")
def create():
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return jsonify(error="title required"), 400
    t = {"id": NEXT[0], "title": title, "done": False}
    NEXT[0] += 1
    TASKS[t["id"]] = t
    return jsonify(t), 201

@app.get("/tasks")
def list_tasks():
    return jsonify(list(TASKS.values()))

@app.get("/tasks/<int:tid>")
def get(tid):
    if tid not in TASKS: abort(404)
    return jsonify(TASKS[tid])

@app.patch("/tasks/<int:tid>")
def patch(tid):
    if tid not in TASKS: abort(404)
    data = request.get_json(silent=True) or {}
    if "done" in data: TASKS[tid]["done"] = bool(data["done"])
    if "title" in data: TASKS[tid]["title"] = data["title"]
    return jsonify(TASKS[tid])

@app.delete("/tasks/<int:tid>")
def delete(tid):
    if tid not in TASKS: abort(404)
    del TASKS[tid]
    return "", 204
