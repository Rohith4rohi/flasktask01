from flask import Flask,render_template,request,flash,redirect,url_for
import config,os
import mysql.connector

app =Flask(__name__)

app.secret_key='task2'

try:
    def get_db_connection():
        return mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
            )
    conn = get_db_connection()
    print("Database Connected Successfully")
    conn.close()
except Exception as e:
    print("Database Connection Failed:", e)

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS feedback (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        email VARCHAR(100),
        message VARCHAR(2000),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()

@app.route('/')
@app.route('/home')
def home():
    return render_template("home.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/feedback')
def add_feedback():
    return render_template("add_feedback.html")

@app.route("/submit", methods=["GET","POST"])
def submit():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO feedback (name, email, message) VALUES (%s, %s, %s)",
        (name, email, message)
    )

    conn.commit()
    cursor.close()
    conn.close()

    flash("Feedback stored successfully", "success")
    return redirect(url_for('add_feedback'))


if __name__=="__main__":
    init_db() 
    app.run(port=5000,debug=config.DEBUG)