from flask import Flask, render_template, request, redirect, url_for
from openai import OpenAI
import config  # make sure your config.py has API key: client = OpenAI(api_key="your_api_key")

app = Flask(__name__)

# Store tasks in memory
tasks = []
client = OpenAI(api_key=config.OPENAI_API_KEY)

@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    if task:
        tasks.append(task)
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for("index"))

@app.route("/edit/<int:task_id>", methods=["POST"])
def edit_task(task_id):
    new_text = request.form.get("updated_task")
    if 0 <= task_id < len(tasks) and new_text:
        tasks[task_id] = new_text
    return redirect(url_for("index"))

@app.route("/ai_generate", methods=["POST"])
def ai_generate():
    prompt = request.form.get("prompt")
    if prompt:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a task planner. Generate a short to-do list."},
                {"role": "user", "content": f"Generate tasks for: {prompt}"}
            ]
        )
        ai_tasks = response.choices[0].message.content.split("\n")
        for t in ai_tasks:
            if t.strip():
                tasks.append(t.strip(" -•1234567890."))
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
