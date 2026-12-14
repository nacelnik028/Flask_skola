from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/kontakt")
def kontakt():
    return render_template("kontakt.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/monitoring")
def monitoring():
    return render_template("monitoring.html")

app.run(host="127.0.0.1", port=5001, debug=True)