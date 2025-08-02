import sqlite3

conn = sqlite3.connect('alumnos.db')
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS alumno (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    edad INTEGER NOT NULL
)
""")
conn.commit()
conn.close()
print("Base de datos creada con éxito.")