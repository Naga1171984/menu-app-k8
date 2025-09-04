import os
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "yourpassword")
DB_NAME = os.getenv("DB_NAME", "menu_app")

def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

@app.route("/", methods=["GET", "POST"])
def menu():
    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]
        price = request.form["price"]
        cur.execute("INSERT INTO items (name, description, price) VALUES (%s, %s, %s)", 
                    (name, description, price))
        conn.commit()
        return redirect(url_for("menu"))

    cur.execute("SELECT * FROM items")
    items = cur.fetchall()

    selected = None
    item_id = request.args.get("id")
    if item_id:
        cur.execute("SELECT * FROM items WHERE id=%s", (item_id,))
        selected = cur.fetchone()

    conn.close()
    return render_template("index.html", items=items, selected=selected)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
