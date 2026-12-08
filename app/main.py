"""A small to-do list API used to practise CI/CD.

Data is kept in memory, so it resets when the app restarts.
That keeps the project simple: no database to set up yet.
"""

import os

from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    todos = {}
    next_id = {"value": 1}

    @app.get("/health")
    def health():
        # Used by Docker, Kubernetes and monitoring to check the app is alive.
        return jsonify(status="ok", version=os.getenv("APP_VERSION", "dev"))

    @app.get("/todos")
    def list_todos():
        return jsonify(list(todos.values()))

    @app.post("/todos")
    def create_todo():
        data = request.get_json(silent=True) or {}
        title = str(data.get("title", "")).strip()
        if not title:
            return jsonify(error="'title' is required"), 400

        todo = {"id": next_id["value"], "title": title, "done": False}
        todos[todo["id"]] = todo
        next_id["value"] += 1
        return jsonify(todo), 201

    @app.get("/todos/<int:todo_id>")
    def get_todo(todo_id):
        todo = todos.get(todo_id)
        if todo is None:
            return jsonify(error="not found"), 404
        return jsonify(todo)

    @app.patch("/todos/<int:todo_id>")
    def update_todo(todo_id):
        todo = todos.get(todo_id)
        if todo is None:
            return jsonify(error="not found"), 404
        data = request.get_json(silent=True) or {}
        if "title" in data:
            title = str(data["title"]).strip()
            if not title:
                return jsonify(error="'title' cannot be empty"), 400
            todo["title"] = title
        if "done" in data:
            todo["done"] = bool(data["done"])
        return jsonify(todo)

    @app.delete("/todos/<int:todo_id>")
    def delete_todo(todo_id):
        if todos.pop(todo_id, None) is None:
            return jsonify(error="not found"), 404
        return "", 204

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
