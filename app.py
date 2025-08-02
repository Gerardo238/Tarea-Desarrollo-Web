from flask import Flask, render_template, request, redirect
from database import get_all_alumnos, insert_alumno, get_alumno, update_alumno, delete_alumno

app = Flask(__name__)

@app.route('/')
def index():
    alumnos = get_all_alumnos()
    return render_template('index.html', alumnos=alumnos)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']
        insert_alumno(nombre, apellido, edad)
        return redirect('/')
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    alumno = get_alumno(id)
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']
        update_alumno(id, nombre, apellido, edad)
        return redirect('/')
    return render_template('edit.html', alumno=alumno)

@app.route('/delete/<int:id>')
def delete(id):
    delete_alumno(id)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)