import sqlite3
from flask import Flask, request

app = Flask(__name__)

def find_user(conn: sqlite3.Connection, username: str):
  cur = conn.cursor()
  cur.execute("SELECT id, username FROM users WHERE username = ?", (username,))
  return cur.fetchall()

@app.route("/user")
def get_user():
  username = request.args.get("username", "")
  conn = sqlite3.connect(":memory:")
  return str(find_user(conn, username))
