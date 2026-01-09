from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DATABASE = "faias.db"


# =========================
# DATABASE CONNECTION
# =========================
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # enables dict-like access
    return conn


# =========================
# INITIALIZE DATABASE
# =========================
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            admin_id TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            password TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS authentic_persons (
            id TEXT PRIMARY KEY,
            name TEXT,
            date_added TEXT
        )
    """)

    conn.commit()
    conn.close()


# =========================
# ROUTES
# =========================

@app.route("/")
def index():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    # Authentication logic can be added later
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    conn = get_db_connection()
    admin_count = conn.execute("SELECT COUNT(*) FROM admin").fetchone()[0]
    conn.close()
    return render_template("dashboard.html", admin_count=admin_count)


@app.route("/authorized-users")
def authorized_users():
    conn = get_db_connection()
    users = conn.execute("SELECT * FROM authentic_persons").fetchall()
    conn.close()
    return render_template("list.html", users=users)


@app.route("/register")
def register():
    return render_template("registration.html")


@app.route("/settings")
def settings():
    return render_template("settings.html")


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
