import os
import sqlite3
from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)
app.config["DB_PATH"] = os.getenv("DB_PATH", "students.db")

PAGE = """
<h1>Student List</h1>
<form method="post" action="/add">
  <input name="name" placeholder="Student name" required>
  <button>Add</button>
</form>
<ul>
{% for id, name in students %}
  <li>{{ name }}
    <form method="post" action="/delete/{{ id }}" style="display:inline">
      <button>Delete</button>
    </form>
  </li>
{% endfor %}
</ul>
"""

def query(sql, args=()):
    db = sqlite3.connect(app.config["DB_PATH"])
    try:
        with db:  # auto commit
            db.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
            return db.execute(sql, args).fetchall()
    finally:
        db.close()

@app.route("/")
def home():
    return render_template_string(PAGE, students=query("SELECT id, name FROM students"))

@app.post("/add")
def add():
    name = request.form.get("name", "").strip()
    if name:
        query("INSERT INTO students (name) VALUES (?)", (name,))
    return redirect("/")

@app.post("/delete/<int:student_id>")
def delete(student_id):
    query("DELETE FROM students WHERE id = ?", (student_id,))
    return redirect("/")
