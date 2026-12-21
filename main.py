"""To-do web app. Install: pip install flask   Run: python app.py"""
import json
import uuid
from pathlib import Path

from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)
DATA_FILE = Path(__file__).with_name("web_tasks.json")

PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>To-Do</title>
<style>
  :root { color-scheme: light dark; }
  body { font-family: system-ui, sans-serif; max-width: 480px; margin: 40px auto; padding: 0 16px; }
  form { margin: 0; }
  .add, li { display: flex; gap: 8px; align-items: center; }
  input { flex: 1; padding: 10px; font-size: 16px; }
  button { padding: 8px 12px; cursor: pointer; }
  ul { list-style: none; padding: 0; }
  li { padding: 8px 0; border-bottom: 1px solid #8884; }
  span { flex: 1; overflow-wrap: anywhere; }
  .done { text-decoration: line-through; opacity: .5; }
</style>
</head>
<body>
  <h1>To-Do</h1>
  <form class="add" method="post" action="{{ url_for('add') }}">
    <input name="title" placeholder="What needs doing?" required autofocus>
    <button>Add</button>
  </form>
  <ul>
  {% for task in tasks %}
    <li>
      <form method="post" action="{{ url_for('toggle', task_id=task.id) }}">
        <button aria-label="Done or undo">{{ '✔' if task.done else '○' }}</button>
      </form>
      <span class="{{ 'done' if task.done }}">{{ task.title }}</span>
      <form method="post" action="{{ url_for('delete', task_id=task.id) }}">
        <button aria-label="Delete">✕</button>
      </form>
    </li>
  {% else %}
    <li>No tasks yet.</li>
  {% endfor %}
  </ul>
  <p>{{ tasks | rejectattr('done') | list | length }} left</p>
</body>
</html>
"""


def load_tasks():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


@app.get("/")
def home():
    return render_template_string(PAGE, tasks=load_tasks())


@app.post("/add")
def add():
    title = request.form.get("title", "").strip()
    if title:
        tasks = load_tasks()
        tasks.append({"id": uuid.uuid4().hex, "title": title, "done": False})
        save_tasks(tasks)
    return redirect(url_for("home"))


@app.post("/toggle/<task_id>")
def toggle(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task.get("id") == task_id:
            task["done"] = not task["done"]
    save_tasks(tasks)
    return redirect(url_for("home"))


@app.post("/delete/<task_id>")
def delete(task_id):
    save_tasks([t for t in load_tasks() if t.get("id") != task_id])
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
