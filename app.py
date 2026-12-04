from flask import Flask, request
import sqlite3

app = Flask(__name__)
db = sqlite3.connect("datos.db", check_same_thread=False)
db.execute("CREATE TABLE IF NOT EXISTS personas (nombre TEXT)")

@app.post("/guardar")
def guardar():
    nombre = request.form["nombre"]
    db.execute("INSERT INTO personas VALUES (?)", (nombre,))
    db.commit()
    return "Guardado"


if __name__ == "__main__":
    app.run(debug=True)

