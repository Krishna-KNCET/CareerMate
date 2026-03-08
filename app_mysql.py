import os
from flask import Flask, request, jsonify
import mysql.connector
from mysql.connector import Error
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Basic DB connector

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASS", ""),
        database=os.getenv("DB_NAME", "user_db"),
        auth_plugin="mysql_native_password",
    )


@app.route("/")
def health():
    return jsonify({"ok": True, "message": "User service running"})


@app.route("/register", methods=["POST"])
def register():
    form = request.form
    name = form.get("name", "").strip()
    username = form.get("username", "").strip()
    email = form.get("email", "").strip()
    password = form.get("password", "").strip()

    if not all([name, username, email, password]):
        return jsonify({"ok": False, "error": "All fields are required"}), 400
    if "@" not in email or "." not in email.split("@")[-1]:
        return jsonify({"ok": False, "error": "Invalid email"}), 400
    if len(username) < 3:
        return jsonify({"ok": False, "error": "Username must be at least 3 characters"}), 400
    if len(password) < 6:
        return jsonify({"ok": False, "error": "Password must be at least 6 characters"}), 400

    hashed = generate_password_hash(password)

    conn = None
    cur = None
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (name, username, email, password) VALUES (%s, %s, %s, %s)",
            (name, username, email, hashed),
        )
        conn.commit()
        return jsonify({"ok": True, "message": "Registered successfully"}), 201
    except Error as e:
        if hasattr(e, "errno") and e.errno == 1062:
            return jsonify({"ok": False, "error": "Username already exists"}), 409
        return jsonify({"ok": False, "error": f"Database error: {e}"}), 500
    finally:
        if cur:
            cur.close()
        if conn and conn.is_connected():
            conn.close()


@app.route("/login", methods=["POST"])
def login():
    form = request.form
    username = form.get("username", "").strip()
    password = form.get("password", "").strip()

    if not username or not password:
        return jsonify({"ok": False, "error": "Username and password are required"}), 400

    conn = None
    cur = None
    try:
        conn = get_db()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cur.fetchone()
        if user and check_password_hash(user["password"], password):
            return jsonify({"ok": True, "message": "Login successful"}), 200
        return jsonify({"ok": False, "error": "Invalid credentials"}), 401
    except Error as e:
        return jsonify({"ok": False, "error": f"Database error: {e}"}), 500
    finally:
        if cur:
            cur.close()
        if conn and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    app.run(debug=True)
