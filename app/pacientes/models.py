from app import db


class Paciente(db.Model):
    __tablename__ = "pacientes"

    id_paciente = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    telefono = db.Column(db.String, nullable=False)

    def __repr__(self):
        return f"<PACIENTE: {self.nombre} - {self.telefono}>"
