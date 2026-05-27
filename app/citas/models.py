from app import db


class Cita(db.Model):

    __tablename__ = "citas"

    id_cita = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.Date, nullable=False)
    hora = db.Column(db.Time, nullable=False)

    id_medico = db.Column(
        db.Integer, db.ForeignKey("medicos.id_medico"), nullable=False
    )

    id_paciente = db.Column(
        db.Integer, db.ForeignKey("pacientes.id_paciente"), nullable=False
    )

    # RELACIONES
    medico = db.relationship("Medico", backref="citas")
    paciente = db.relationship("Paciente", backref="citas")
