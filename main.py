from flask import Flask, render_template, request, redirect, url_for
from storage import get_habits, add_habit, toggle_habit, delete_habit, edit_habit

app = Flask(__name__)

@app.route("/")
def home():
    habits = get_habits()

    filter_type = request.args.get("filter", "all")

    if filter_type == "pending":
        habits = [h for h in habits if not h["completed"]]
    elif filter_type == "completed":
        habits = [h for h in habits if h["completed"]]

    habits = sorted(habits, key=lambda h: h["completed"])

    total = len(get_habits())
    completed = len([h for h in get_habits() if h["completed"]])
    pending = total - completed

    return render_template(
        "index.html",
        habits=habits,
        editing_id=None,
        total=total,
        completed=completed,
        pending=pending,
        filter_type=filter_type
    )
    
@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    add_habit(name)
    return redirect(url_for("home"))
    
@app.route("/toggle/<int:habit_id>", methods=["POST"])
def toggle(habit_id):
    toggle_habit(habit_id)
    return redirect(url_for("home"))

@app.route("/delete/<int:habit_id>", methods=["POST"])
def delete(habit_id):
    delete_habit(habit_id)
    return redirect(url_for("home"))

@app.route("/edit/<int:habit_id>", methods=["POST"])
def edit(habit_id):
    new_name = request.form["new_name"]
    edit_habit(habit_id, new_name)
    return redirect(url_for("home"))

@app.route("/edit/<int:habit_id>")
def edit_page(habit_id):
    habits = get_habits()
    return render_template("index.html", habits=habits, editing_id=habit_id)

if __name__ == "__main__":
    app.run(debug=True)