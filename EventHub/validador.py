from datetime import datetime
import re

def validar_evento(form):
    nome = form.get("nome", "").strip()
    descricao = form.get("descricao", "").strip()
    data_texto = form.get("data", "").strip()
    local = form.get("local", "").strip()
    categoria = form.get("categoria", "").strip()
    vagas_texto = form.get("vagas", "").strip()

    if not all([nome, data_texto, local, categoria, vagas_texto]):
        return None, "Preencha todos os campos obrigatórios."
    if len(nome) > 100 or len(local) > 150 or len(categoria) > 50:
        return None, "Um ou mais campos excedem o limite de caracteres."
    try:
        data_evento = datetime.strptime(data_texto, "%Y-%m-%d").date()
        vagas = int(vagas_texto)
    except ValueError:
        return None, "Informe uma data válida e a quantidade de vagas como número inteiro."
    if vagas <= 0:
        return None, "A quantidade de vagas deve ser maior que zero."
    return {
        "nome": nome,
        "descricao": descricao or None,
        "data": data_evento,
        "local": local,
        "categoria": categoria,
        "vagas": vagas,
    }, None

def validar_participante(form):
    nome = form.get("nome", "").strip()
    email = form.get("email", "").strip().lower()
    evento_texto = form.get("evento_id", "").strip()

    if not nome or not email or not evento_texto:
        return None, "Preencha nome, e-mail e selecione um evento."
    if len(nome) > 100 or len(email) > 120:
        return None, "Nome ou e-mail excede o limite permitido."
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return None, "Informe um endereço de e-mail válido."
    try:
        evento_id = int(evento_texto)
    except ValueError:
        return None, "Selecione um evento válido."
    if evento_id <= 0:
        return None, "Selecione um evento válido."
    return {"nome": nome, "email": email, "evento_id": evento_id}, None
