from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ──────────────────────────────────────────
#  BASE DE DATOS FALSA  (lista en memoria)
#  Se reinicia cada vez que reinicias Flask
# ──────────────────────────────────────────
productos = [
    {"id": 1, "nombre": "Cuaderno",   "marca": "Norma",         "cantidad": 50,  "precio": 2.50, },
    {"id": 2, "nombre": "Lápiz HB",   "marca": "Mirado",         "cantidad": 100, "precio": 0.30, },
    {"id": 3, "nombre": "Borrador",   "marca": "Pelikan",        "cantidad": 80,  "precio": 0.50, },
    {"id": 4, "nombre": "Regla",      "marca": "Faber-Castell",  "cantidad": 40,  "precio": 1.00, },
    {"id": 5, "nombre": "Colores",    "marca": "Crayola",        "cantidad": 60,  "precio": 3.20, },
    {"id": 6, "nombre": "Marcadores", "marca": "Sharpie",        "cantidad": 35,  "precio": 4.50, },
    {"id": 7, "nombre": "Tijeras",    "marca": "Maped",          "cantidad": 25,  "precio": 2.80, },
    {"id": 8, "nombre": "Pegante",    "marca": "UHU",            "cantidad": 45,  "precio": 1.70, },
    {"id": 9, "nombre": "Cinta",      "marca": "3M",             "cantidad": 15,  "precio": 1.90, },
]
siguiente_id = 9


# ── READ ──────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html", productos=productos)


# ── CREATE ────────────────────────────────
@app.route("/agregar", methods=["POST"])
def agregar():
    global siguiente_id
    productos.append({
        "id":       siguiente_id,
        "nombre":   request.form["nombre"],
        "marca":   request.form["marca"],
        "cantidad": int(request.form["cantidad"]),
        "precio":   float(request.form["precio"]), 
    })
    siguiente_id += 1
    return redirect(url_for("index"))


# ── UPDATE ────────────────────────────────
@app.route("/editar/<int:id>", methods=["POST"])
def editar(id):
    for p in productos:
        if p["id"] == id:
            p["nombre"]   = request.form["nombre"]
            p["marca"]    = request.form["marca"] 
            p["cantidad"] = int(request.form["cantidad"])
            p["precio"]   = float(request.form["precio"])
    return redirect(url_for("index"))


# ── DELETE ────────────────────────────────
@app.route("/eliminar/<int:id>")
def eliminar(id):
    productos[:] = [p for p in productos if p["id"] != id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
