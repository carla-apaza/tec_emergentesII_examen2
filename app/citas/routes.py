from flask import request, render_template, redirect, url_for, Blueprint
from datetime import datetime

from app import db

from app.citas.models import Cita
from app.medicos.models import Medico
from app.pacientes.models import Paciente

bp_citas = Blueprint("bp_citas", __name__, template_folder="templates")


# LISTAR CITAS
@bp_citas.route("/")
def index():

    citas = Cita.query.all()

    return render_template("cita/index.html", citas=citas)


# CREAR CITA
@bp_citas.route("/create", methods=["GET", "POST"])
def create():

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == "GET":

        return render_template("cita/create.html", medicos=medicos, pacientes=pacientes)

    elif request.method == "POST":

        fecha = datetime.strptime(request.form.get("fecha"), "%Y-%m-%d").date()

        hora = datetime.fromisoformat(f"2000-01-01 {request.form.get('hora')}").time()

        id_medico = request.form.get("medico_id")
        id_paciente = request.form.get("paciente_id")

        cita = Cita(
            fecha=fecha, hora=hora, id_medico=id_medico, id_paciente=id_paciente
        )

        db.session.add(cita)
        db.session.commit()

        return redirect(url_for("bp_citas.index"))


# EDITAR CITA
@bp_citas.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    cita = Cita.query.get_or_404(id)

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == "GET":

        return render_template(
            "cita/edit.html", cita=cita, medicos=medicos, pacientes=pacientes
        )

    elif request.method == "POST":

        fecha = datetime.strptime(request.form.get("fecha"), "%Y-%m-%d").date()

        hora = datetime.fromisoformat(f"2000-01-01 {request.form.get('hora')}").time()

        cita.fecha = fecha
        cita.hora = hora
        cita.id_medico = request.form.get("medico_id")
        cita.id_paciente = request.form.get("paciente_id")

        db.session.commit()

        return redirect(url_for("bp_citas.index"))


# ELIMINAR CITA
@bp_citas.route("/delete/<int:id>", methods=["POST"])
def delete(id):

    cita = Cita.query.get_or_404(id)

    db.session.delete(cita)
    db.session.commit()

    return redirect(url_for("bp_citas.index"))
