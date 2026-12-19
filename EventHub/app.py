from flask import Flask, render_template, request, redirect, url_for, flash
from extencao import db
from models import Evento, Participante
from datetime import datetime, date
from pathlib import Path
from sqlalchemy import func
from validador import validar_evento, validar_participante

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "Aquiéachavesecretadonossoapp"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///eventhub.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def dashboard():
        total_eventos = Evento.query.count()
        total_participantes = Participante.query.count()
        eventos = (
            db.session.query(Evento, func.count(Participante.id).label("inscritos"))
            .outerjoin(Participante)
            .group_by(Evento.id)
            .order_by(Evento.data)
            .limit(5)
            .all()
        )
        return render_template(
            "dashboard.html",
            total_eventos=total_eventos,
            total_participantes=total_participantes,
            eventos=eventos,
        )

    @app.route("/eventos")
    def listar_eventos():
        termo = request.args.get("q", "").strip()
        consulta = Evento.query
        if termo:
            consulta = consulta.filter(
                db.or_(Evento.nome.ilike(f"%{termo}%"),
                       Evento.categoria.ilike(f"%{termo}%"),
                       Evento.local.ilike(f"%{termo}%"))
            )
        eventos = consulta.order_by(Evento.data).all()
        return render_template("eventos.html", eventos=eventos, termo=termo)

    @app.route("/eventos/novo", methods=["GET", "POST"])
    def novo_evento():
        if request.method == "POST":
            dados, erro = validar_evento(request.form)
            if erro:
                flash(erro, "danger")
            else:
                evento = Evento(**dados)
                db.session.add(evento)
                db.session.commit()
                flash("Evento cadastrado com sucesso!", "success")
                return redirect(url_for("listar_eventos"))
        return render_template("evento_form.html", evento=None)

    @app.route("/eventos/<int:evento_id>/editar", methods=["GET", "POST"])
    def editar_evento(evento_id):
        evento = Evento.query.get_or_404(evento_id)
        if request.method == "POST":
            dados, erro = validar_evento(request.form)
            if not erro and dados["vagas"] < len(evento.participantes):
                erro = "A quantidade de vagas não pode ser menor que o número de participantes já inscritos."
            if erro:
                flash(erro, "danger")
            else:
                for campo, valor in dados.items():
                    setattr(evento, campo, valor)
                db.session.commit()
                flash("Evento atualizado com sucesso!", "success")
                return redirect(url_for("listar_eventos"))
        return render_template("evento_form.html", evento=evento)

    @app.route("/eventos/<int:evento_id>/excluir", methods=["POST"])
    def excluir_evento(evento_id):
        evento = Evento.query.get_or_404(evento_id)
        if evento.participantes:
            flash("Não é possível excluir um evento com participantes inscritos. Remova as inscrições primeiro.", "danger")
        else:
            db.session.delete(evento)
            db.session.commit()
            flash("Evento excluído com sucesso.", "success")
        return redirect(url_for("listar_eventos"))

    @app.route("/participantes")
    def listar_participantes():
        termo = request.args.get("q", "").strip()
        evento_id = request.args.get("evento_id", type=int)
        consulta = Participante.query.join(Evento)
        if termo:
            consulta = consulta.filter(
                db.or_(Participante.nome.ilike(f"%{termo}%"),
                       Participante.email.ilike(f"%{termo}%"))
            )
        if evento_id:
            consulta = consulta.filter(Participante.evento_id == evento_id)
        participantes = consulta.order_by(Participante.nome).all()
        eventos = Evento.query.order_by(Evento.nome).all()
        return render_template("participantes.html", participantes=participantes,
                               eventos=eventos, termo=termo, evento_id=evento_id)

    @app.route("/participantes/novo", methods=["GET", "POST"])
    def novo_participante():
        eventos = Evento.query.order_by(Evento.nome).all()
        if request.method == "POST":
            dados, erro = validar_participante(request.form)
            if not erro:
                evento = db.session.get(Evento, dados["evento_id"])
                if evento is None:
                    erro = "Selecione um evento válido."
                elif len(evento.participantes) >= evento.vagas:
                    erro = "Este evento não possui vagas disponíveis."
                elif Participante.query.filter_by(
                    email=dados["email"], evento_id=evento.id
                ).first():
                    erro = "Este e-mail já está inscrito neste evento."
            if erro:
                flash(erro, "danger")
            else:
                db.session.add(Participante(**dados))
                db.session.commit()
                flash("Participante inscrito com sucesso!", "success")
                return redirect(url_for("listar_participantes"))
        return render_template("participante_form.html", eventos=eventos)

    @app.route("/participantes/<int:participante_id>/excluir", methods=["POST"])
    def excluir_participante(participante_id):
        participante = Participante.query.get_or_404(participante_id)
        db.session.delete(participante)
        db.session.commit()
        flash("Inscrição removida com sucesso.", "success")
        return redirect(url_for("listar_participantes"))

    @app.route("/relatorios")
    def relatorios():
        resumo = (
            db.session.query(Evento, func.count(Participante.id).label("inscritos"))
            .outerjoin(Participante)
            .group_by(Evento.id)
            .order_by(Evento.data)
            .all()
        )
        return render_template("relatorios.html", resumo=resumo)

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
