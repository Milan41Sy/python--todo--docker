from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

tasks = []

html = """
<!DOCTYPE html>
<html>
<head>
<title>Todo App</title>
</head>
<body>
<h1>Python Todo App</h1>

<form method="POST" action="/add">
<input type="text" name="task">
<button>Add</button>
</form>

<ul>
{% for task in tasks %}
<li>{{ task }}
<a href="/delete/{{loop.index0}}">Delete</a>
</li>
{% endfor %}
</ul>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html,tasks=tasks)

@app.route("/add",methods=["POST"])
def add():
    tasks.append(request.form["task"])
    return redirect("/")

@app.route("/delete/<int:index>")
def delete(index):
    tasks.pop(index)
    return redirect("/")

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)