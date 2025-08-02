import sqlite3

def connect():
    return sqlite3.connect('alumnos.db')

def get_all_alumnos():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM alumno')
    alumnos = cursor.fetchall()
    conn.close()
    return alumnos

def insert_alumno(nombre, apellido, edad):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO alumno (nombre, apellido, edad) VALUES (?, ?, ?)', (nombre, apellido, edad))
    conn.commit()
    conn.close()

def get_alumno(id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM alumno WHERE id = ?', (id,))
    alumno = cursor.fetchone()
    conn.close()
    return alumno

def update_alumno(id, nombre, apellido, edad):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute('UPDATE alumno SET nombre = ?, apellido = ?, edad = ? WHERE id = ?', (nombre, apellido, edad, id))
    conn.commit()
    conn.close()

def delete_alumno(id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM alumno WHERE id = ?', (id,))
    conn.commit()
    conn.close()