import sqlite3
import os
from flask import Flask, render_template, request

app = Flask(__name__)


DATA_DIR = 'data'
DB_PATH = os.path.join(DATA_DIR, 'feedback.db')

def init_db():
    
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS feedback 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, text TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        email = request.form.get('email')
        text = request.form.get('text')
        
        \
        if email and text:
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()
            c.execute("INSERT INTO feedback (email, text) VALUES (?, ?)", (email, text))
            conn.commit()
            conn.close()

        return render_template(
            'index.html',
            button_python='button_python' in request.form,
            button_discord='button_discord' in request.form,
            button_html='button_html' in request.form,
            button_db='button_db' in request.form,
        )
    return render_template('index.html')

@app.route('/feedbacks')
def view_feedbacks():
    with sqlite3.connect(DB_PATH) as conn:
        feedbacks = conn.execute("SELECT * FROM feedback").fetchall()
    return render_template('feedbacks.html', feedbacks=feedbacks)

if __name__ == "__main__":
    app.run(debug=True)