import sqlite3
from flask import Flask, render_template,request, url_for, flash, redirect
app = Flask(__name__)

# This is a "route" that links a function to a URL (in this case, the homepage "/")

@app.route("/", methods=["GET", "POST"])

def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True) 