# Librerías a usar en el módulo
from flask import request, render_template, redirect, url_for, Blueprint

# Referencia a la base de datos
from app import db

# Modelo
from app.pacientes.models import Paciente

# Blueprint
bp_pacientes = Blueprint("bp_pacientes", __name__, template_folder="templates")


# LISTAR PACIENTES
@bp_pacientes.route("/")
def index():

    pacientes = Paciente.query.all()

    return render_template("paciente/index.html", pacientes=pacientes)


# CREAR PACIENTE
@bp_pacientes.route("/create", methods=["GET", "POST"])
def create():

    if request.method == "GET":
        return render_template("paciente/create.html")

    elif request.method == "POST":

        nombre = request.form.get("nombre")
        telefono = request.form.get("telefono")

        paciente = Paciente(nombre=nombre, telefono=telefono)

        db.session.add(paciente)
        db.session.commit()

        return redirect(url_for("bp_pacientes.index"))


# EDITAR PACIENTE
@bp_pacientes.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    paciente = Paciente.query.get_or_404(id)

    if request.method == "GET":

        return render_template("paciente/edit.html", paciente=paciente)

    elif request.method == "POST":

        paciente.nombre = request.form.get("nombre")
        paciente.telefono = request.form.get("telefono")

        db.session.commit()

        return redirect(url_for("bp_pacientes.index"))


# ELIMINAR PACIENTE
@bp_pacientes.route("/delete/<int:id>", methods=["POST"])
def delete(id):

    paciente = Paciente.query.get_or_404(id)

    db.session.delete(paciente)
    db.session.commit()

    return redirect(url_for("bp_pacientes.index"))
