# Librerias a usar en el modulo
from flask import request, render_template, redirect, url_for, Blueprint

# Referencia a la base de datos
from app import db

# Modelos con los que interactura el modulo
from app.medicos.models import Medico

bp_medicos = Blueprint("bp_medicos", __name__, template_folder="templates")


@bp_medicos.route("/")
def index():
    medicos = Medico.query.all()
    return render_template("medico/index.html", medicos=medicos)


@bp_medicos.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "GET":
        return render_template("medico/create.html")
    elif request.method == "POST":
        nombre = request.form.get("nombre")
        especialidad = request.form.get("especialidad")

        # Crear un objeto medico
        medico = Medico(nombre=nombre, especialidad=especialidad)

        # Insertar en la bd a traves del ORM
        db.session.add(medico)
        db.session.commit()

        # Redireccion al listado de medicos
        return redirect(url_for("bp_medicos.index"))


# --- OPERACIÓN EDITAR ---
@bp_medicos.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    # Buscamos al medico por su ID principal o devolvemos error 404 si no existe
    medico = Medico.query.get_or_404(id)

    if request.method == "GET":
        return render_template("medico/edit.html", medico=medico)

    elif request.method == "POST":
        medico.nombre = request.form.get("nombre")
        medico.especialidad = request.form.get("especialidad")

        db.session.commit()  # Guardamos los cambios efectuados sobre el objeto
        return redirect(url_for("bp_medicos.index"))


# --- OPERACIÓN ELIMINAR ---
@bp_medicos.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    medico = Medico.query.get_or_404(id)
    db.session.delete(medico)  # Eliminamos el registro
    db.session.commit()
    return redirect(url_for("bp_medicos.index"))
