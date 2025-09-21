from flask import Flask, render_template, request, redirect, url_for, session
import multiprocessing
import autocall
import os

app = Flask(__name__)
app.secret_key = os.getenv("APP_SECRET_KEY", "super_secret_key_change_me")  # change this!

# Simple login (you can move these to environment variables for safety)
USERNAME = os.getenv("APP_USERNAME", "admin")
PASSWORD = os.getenv("APP_PASSWORD", "mypassword123")

process = None
scheduled_hour, scheduled_minute = 9, 0

def start_bot():
    autocall.run_bot(hour=scheduled_hour, minute=scheduled_minute)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == USERNAME and request.form["password"] == PASSWORD:
            session["logged_in"] = True
            return redirect(url_for("home"))
        return "❌ Invalid credentials"
    return render_template("login.html")

@app.route("/home")
def home():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    global process, scheduled_hour, scheduled_minute
    status = "Running" if process and process.is_alive() else "Stopped"
    return render_template("index.html", status=status,
                           hour=scheduled_hour, minute=scheduled_minute)

@app.route("/start")
def start():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    global process
    if not process or not process.is_alive():
        process = multiprocessing.Process(target=start_bot)
        process.start()
    return redirect(url_for("home"))

@app.route("/stop")
def stop():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    global process
    if process and process.is_alive():
        process.terminate()
    return redirect(url_for("home"))

@app.route("/set_time", methods=["POST"])
def set_time():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    global scheduled_hour, scheduled_minute, process
    scheduled_hour = int(request.form.get("hour"))
    scheduled_minute = int(request.form.get("minute"))

    if process and process.is_alive():
        process.terminate()
        process = multiprocessing.Process(target=start_bot)
        process.start()

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
