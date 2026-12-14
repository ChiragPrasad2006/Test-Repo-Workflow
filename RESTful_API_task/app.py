from flask import Flask, jsonify, request, url_for

app = Flask(__name__)
tasks = []
next_id = 1

@app.get("/tasks")
def get_tasks():
    return jsonify({"tasks": tasks}), 200

@app.get("/tasks/<int:task_id>")
def get_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return jsonify(task), 200
    return jsonify({"error": "Task not found"}), 404

@app.post("/tasks")
def create_task():
    global next_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400
    task_text = data.get("task")
    if not isinstance(task_text, str) or not task_text.strip():
        return jsonify({"error": "Task must be a non-empty string"}), 400
    task = {
        "id": next_id,
        "task": task_text.strip(),
        "completed": False,
    }
    tasks.append(task)
    next_id += 1
    response = jsonify(task)
    response.status_code = 201
    response.headers["Location"] = url_for("get_task", task_id=task["id"])
    return response

@app.put("/tasks/<int:task_id>")
def update_task(task_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400
    task_text = data.get("task")
    completed = data.get("completed")
    if not isinstance(task_text, str) or not task_text.strip():
        return jsonify({"error": "Task must be a non-empty string"}), 400
    if not isinstance(completed, bool):
        return jsonify({"error": "Completed must be true or false"}), 400
    for task in tasks:
        if task["id"] == task_id:
            task["task"] = task_text.strip()
            task["completed"] = completed
            return jsonify(task), 200
    return jsonify({"error": "Task not found"}), 404

@app.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return "", 204
    return jsonify({"error": "Task not found"}), 404

if __name__ == "__main__":
    app.run()
