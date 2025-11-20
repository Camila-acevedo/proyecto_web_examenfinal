from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

# ---------------------- EJERCICIO 1 ----------------------
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = int(request.form["edad"])
        tarros = int(request.form["tarros"])

        total_sin_desc = tarros * 9000

        if edad < 18:
            descuento = 0
        elif 18 <= edad <= 30:
            descuento = 0.15
        else:
            descuento = 0.25

        total_con_desc = total_sin_desc * (1 - descuento)

        return render_template(
            "resultado1.html",
            nombre=nombre,
            total_sin_desc=total_sin_desc,
            total_con_desc=total_con_desc
        )

    return render_template("ejercicio1.html")

# ---------------------- EJERCICIO 2 ----------------------
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        usuario = request.form["usuario"]
        clave = request.form["clave"]

        if usuario == "juan" and clave == "admin":
            mensaje = "Bienvenido administrador juan"
        elif usuario == "pepe" and clave == "user":
            mensaje = "Bienvenido usuario pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"

        return render_template("resultado2.html", mensaje=mensaje)

    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)
