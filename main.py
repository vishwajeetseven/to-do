"""To-do app for Vercel. Tasks are saved in each visitor's browser."""
from flask import Flask

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>To-Do</title>
<style>
  :root { color-scheme: light dark; }
  body { font-family: system-ui, sans-serif; max-width: 480px; margin: 40px auto; padding: 0 16px; }
  form, li { display: flex; gap: 8px; align-items: center; }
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
<form id="form">
  <input id="title" placeholder="What needs doing?" required autofocus>
  <button>Add</button>
</form>
<ul id="list"></ul>
<p id="left"></p>
<script>
let tasks = [];
try { tasks = JSON.parse(localStorage.getItem("tasks")) || []; } catch (e) {}
const list = document.getElementById("list");
const input = document.getElementById("title");

function button(label, action) {
  const b = document.createElement("button");
  b.textContent = label;
  b.onclick = () => { action(); update(); };
  return b;
}

function update() {
  try { localStorage.setItem("tasks", JSON.stringify(tasks)); } catch (e) {}
  list.replaceChildren(...tasks.map((task, i) => {
    const li = document.createElement("li");
    const text = document.createElement("span");
    text.textContent = task.title;
    if (task.done) text.className = "done";
    li.append(
      button(task.done ? "✔" : "○", () => task.done = !task.done),
      text,
      button("✕", () => tasks.splice(i, 1))
    );
    return li;
  }));
  document.getElementById("left").textContent =
    tasks.filter(t => !t.done).length + " left";
}

document.getElementById("form").onsubmit = event => {
  event.preventDefault();
  const title = input.value.trim();
  if (title) tasks.push({ title, done: false });
  input.value = "";
  update();
};
update();
</script>
</body>
</html>"""


@app.get("/")
def home():
    return PAGE


if __name__ == "__main__":
    app.run(port=5001)
