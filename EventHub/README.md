# EventHub — Sistema de Gerenciamento de Eventos

Aplicação web acadêmica desenvolvida com Python, Flask, Flask-SQLAlchemy e SQLite.

## Requisitos
- Python 3.10 ou superior
- Visual Studio Code (recomendado)

## Instalação no Windows

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Acesse http://127.0.0.1:5000

O banco SQLite é criado automaticamente na primeira execução.

## Funcionalidades implementadas nesta versão inicial
- Dashboard com contagem de eventos e participantes.
- Cadastro, listagem, edição e exclusão controlada de eventos.
- Cadastro e listagem de participantes.
- Relacionamento 1:N entre eventos e participantes.
- Busca de eventos e participantes.
- Filtro de participantes por evento.
- Relatório de quantidade de inscritos por evento.
- Validação de campos, e-mail, vagas e inscrições duplicadas.

## Estrutura
- `app.py`: criação da aplicação e rotas.
- `models.py`: modelos e relacionamento do banco.
- `validador.py`: funções de validação.
- `extencao.py`: extensão SQLAlchemy.
- `templates/`: páginas HTML.
- `static/css/style.css`: estilos.

Grupo:
Gleydson Dallyson Pimenta de Brito
Athos Gabriel Medeiros de Brito
