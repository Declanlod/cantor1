from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

# Database connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",          # change if your MySQL has a password
        database="cantor_college"
    )

@app.route("/")
def home():
    return "<h1>Cantor College Backend Running</h1>"

@app.route("/courses")
def courses():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses")
    courses = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("courses.html", courses=courses)

if __name__ == "__main__":
    app.run(debug=True)
