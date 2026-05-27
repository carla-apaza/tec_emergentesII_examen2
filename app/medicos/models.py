from app import db


class Medico(db.Model):
    __tablename__ = "medicos"

    id_medico = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    especialidad = db.Column(db.String, nullable=False)

    def __repr__(self):
        return f"<MEDICO: {self.nombre} - {self.especialidad}>"
