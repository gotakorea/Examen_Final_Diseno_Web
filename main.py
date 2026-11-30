from flask import Flask, render_template, request

app = Flask(__name__)


def calcular_compra(edad, cantidad):
    precio_tarros = 9000
    total_sin_descuento = cantidad * precio_tarros

    if edad >= 18 and edad <= 30:
        descuento = 0.15
    elif edad > 30:
        descuento = 0.25
    else:
        descuento = 0

    total_descuento = total_sin_descuento * descuento
    total_pagar = total_sin_descuento - total_descuento

    return total_sin_descuento, descuento, total_pagar


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        edad = int(request.form.get("edad"))
        cantidad = int(request.form.get("cantidad"))

        total_sin_descuento, descuento, total_pagar = calcular_compra(edad, cantidad)

        return render_template(
            "resultado_pintura.html",
            nombre=nombre,
            edad=edad,
            cantidad=cantidad,
            total_sin_descuento=total_sin_descuento,
            descuento=descuento,
            total_pagar=total_pagar
        )

    return render_template("ejercicio1.html")


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        usuario = request.form.get("usuario")
        contrasena = request.form.get("contrasena")

        if usuario == "juan" and contrasena == "admin":
            mensaje = "Bienvenido administrador juan"
            correcto = True
        elif usuario == "pepe" and contrasena == "user":
            mensaje = "Bienvenido usuario pepe"
            correcto = True
        else:
            mensaje = "Usuario o contraseña incorrectos"
            correcto = False

        return render_template(
            "resultado_login.html",
            mensaje=mensaje,
            correcto=correcto
        )

    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)
