from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS alerts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        message TEXT,
        time DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        message TEXT
    )
    """)

    conn.commit()
    conn.close()

create_tables()

@app.route("/")
def home():
    return "FAIAS Backend Running"

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    conn = get_db()
    cur = conn.cursor()

    # Check if email already exists
    existing_user = cur.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    ).fetchone()

    if existing_user:
        conn.close()
        return jsonify({"error": "Email already registered"})

    # Insert new user
    cur.execute(
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        (name, email, password)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Registered Successfully"})


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    conn = get_db()
    user = conn.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (data["email"], data["password"])
    ).fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login Successful"})
    return jsonify({"error": "Invalid Credentials"})

@app.route("/alerts")
def alerts():
    conn = get_db()
    data = conn.execute("SELECT * FROM alerts").fetchall()
    conn.close()
    return jsonify([dict(x) for x in data])

@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.json
    conn = get_db()
    conn.execute(
        "INSERT INTO feedback (email,message) VALUES (?,?)",
        (data["email"], data["message"])
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Feedback Submitted"})

if __name__ == "__main__":
    print("Starting server...")
    app.run(debug=True)
