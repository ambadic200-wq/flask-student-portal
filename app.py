from flask import Flask, render_template, request, redirect, url_for, session
import psycopg2

app = Flask(__name__)
app.secret_key = "secret123"   # REQUIRED for greeting/session

# PostgreSQL connection
conn = psycopg2.connect(
    database="people",
    user="postgres",
    password="12345",
    host="localhost",
    port="5432"
)

# ----------------- HOME / LOGIN -----------------
@app.route('/')
def home():
    return render_template("login.html")

@app.route('/login', methods=['POST'])
def login():
    name = request.form['name']
    password = request.form['password']

    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM login WHERE name=%s AND password=%s",
        (name, password)
    )
    user = cur.fetchone()
    cur.close()

    if user:
        session['user'] = name      # ⭐ STORE USERNAME
        return redirect(url_for('payment'))
    else:
        return render_template(
            "login.html",
            error="❌ Invalid Name or Password"
        )

# ----------------- PAYMENT -----------------
@app.route('/payment', methods=['GET', 'POST'])
def payment():
    if 'user' not in session:
        return redirect(url_for('home'))

    if request.method == 'POST':
        return redirect(url_for('success'))

    return render_template(
        "pages.html",
        username=session['user']    # ⭐ SEND USERNAME
    )

# ----------------- SUCCESS -----------------
@app.route('/success')
def success():
    if 'user' not in session:
        return redirect(url_for('home'))

    return render_template(
        "success.html",
        username=session['user']    # ⭐ GREETING HERE TOO
    )

# ----------------- LOGOUT -----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

# ----------------- RUN APP -----------------
if __name__ == "__main__":
    app.run(debug=True)
