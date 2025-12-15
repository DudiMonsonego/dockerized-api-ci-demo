from flask import Flask, jsonify, render_template
import sqlite3
from flask import g
import os
from datetime import datetime

app = Flask(__name__)
DATABASE = "/app/data/quotes.db"

# --- Counter ---
request_counter = {"quote": 0, "status": 0}

# --- DB connection ---
def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()

# --- API routes ---
@app.route("/api/quote")
def quote():
    request_counter["quote"] += 1
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT text FROM quotes ORDER BY RANDOM() LIMIT 1;")
    result = cur.fetchone()
    return jsonify({"quote": result[0]})

@app.route("/api/status")
def status():
    request_counter["status"] += 1
    return jsonify({
        "status": "ok",
        "time": datetime.utcnow().isoformat() + "Z"
    })

@app.route("/api/stats")
def stats():
    return jsonify(request_counter)

# --- Frontend route ---
@app.route("/")
def home():
    return render_template("index.html")

# --- Main ---
if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        conn.execute("CREATE TABLE quotes (id INTEGER PRIMARY KEY, text TEXT)")
        quotes = [
            "Keep pushing forward.",
            "Stay curious.",
            "Practice makes perfect.",
            "Think different.",
            "Code, sleep, repeat."
        ]
        conn.executemany("INSERT INTO quotes (text) VALUES (?)", [(q,) for q in quotes])
        conn.commit()
        conn.close()
    app.run(host="0.0.0.0", port=5000)
