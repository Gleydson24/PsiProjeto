from extencao import db

class Evento(db.Model):
    __tablename__ = "evento"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text)
    data = db.Column(db.Date, nullable=False)
    local = db.Column(db.String(150), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    vagas = db.Column(db.Integer, nullable=False)

    participantes = db.relationship(
        "Participante", back_populates="evento", lazy=True
    )

class Participante(db.Model):
    __tablename__ = "participante"
    __table_args__ = (
        db.UniqueConstraint("email", "evento_id", name="uq_email_evento"),
    )

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    evento_id = db.Column(db.Integer, db.ForeignKey("evento.id"), nullable=False)

    evento = db.relationship("Evento", back_populates="participantes")
