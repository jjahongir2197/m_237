from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def todo():
    if request.method == "POST":
        task = request.form["task"]
        tasks.append(task)
        return redirect("/")

    return render_template("todo.html", tasks=tasks)

if __name__ == "__main__":
    app.run(debug=True)
