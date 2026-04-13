from flask import Flask, render_template, request, redirect, session
from datetime import datetime
import os, json

app = Flask(__name__)
app.secret_key = "secret123"

USERS_FILE = "users.json"
WORKOUT_FILE = "workouts.json"

# Load users
if os.path.exists(USERS_FILE):
    with open(USERS_FILE, "r") as f:
        users = json.load(f)
else:
    users = {}

# Load workouts
if os.path.exists(WORKOUT_FILE):
    with open(WORKOUT_FILE, "r") as f:
        workouts = json.load(f)
else:
    workouts = {}

def save_users():
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

def save_workouts():
    with open(WORKOUT_FILE, "w") as f:
        json.dump(workouts, f)

# ---------------- AUTH ----------------

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in users:
            return "User already exists"

        users[username] = password
        workouts[username] = []

        save_users()
        save_workouts()

        return redirect("/login")

    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if users.get(username) == password:
            session["user"] = username
            return redirect("/")

        return "Invalid login"

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

# ---------------- APP ----------------

@app.route("/")
def index():
    if "user" not in session:
        return redirect("/login")

    user = session["user"]
    user_workouts = workouts.get(user, [])

    total = sum(w["calories"] for w in user_workouts)

    return render_template("index.html", workouts=user_workouts, total=total, user=user)

@app.route("/add", methods=["POST"])
def add():
    if "user" not in session:
        return redirect("/login")

    user = session["user"]

    name = request.form.get("name")
    duration = int(request.form.get("duration"))

    calories = duration * 5
    date = datetime.now().strftime("%Y-%m-%d")

    workouts[user].append({
        "id": len(workouts[user]),
        "name": name,
        "duration": duration,
        "calories": calories,
        "date": date
    })

    save_workouts()
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    user = session["user"]
    workouts[user] = [w for w in workouts[user] if w["id"] != id]
    save_workouts()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)