from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)
DATABASE = 'students.db'

# Create DB & table if not exists
with sqlite3.connect(DATABASE) as conn:
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT NOT NULL,
            grade TEXT NOT NULL
        );
    ''')

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()
    return render_template('index.html', students=students)

@app.route('/add', methods=('GET', 'POST'))
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        grade = request.form['grade']
        conn = get_db_connection()
        conn.execute('INSERT INTO students (name, roll, grade) VALUES (?, ?, ?)',
                     (name, roll, grade))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add_student.html')

@app.route('/edit/<int:id>', methods=('GET', 'POST'))
def edit_student(id):
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        grade = request.form['grade']
        conn.execute('UPDATE students SET name = ?, roll = ?, grade = ? WHERE id = ?',
                     (name, roll, grade, id))
        conn.commit()
        conn.close()
        return redirect('/')
    conn.close()
    return render_template('edit_student.html', student=student)

@app.route('/delete/<int:id>')
def delete_student(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM students WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(port=1234,debug=True)
