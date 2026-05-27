from flask import Flask, render_template, request
from database.db import get_connection

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():

    selected_student = None

    try:

        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute("SELECT NOW()")
        result = cursor.fetchone()

        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

        if request.method == 'POST':

            student_id = request.form['student_id']

            cursor.execute(
                "SELECT * FROM students WHERE id=%s",
                (student_id,)
            )

            selected_student = cursor.fetchone()

        connection.close()

        return render_template(
            'index.html',
            message='Conexion Exitosa AWS RDS',
            time=result[0],
            students=students,
            selected_student=selected_student
        )

    except Exception as e:

        return render_template(
            'index.html',
            message=f'Error: {str(e)}',
            time=None,
            students=[],
            selected_student=None
        )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8081, debug=True)