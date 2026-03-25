# Gestao de Tarefas com Flask

Aplicativo web simples de lista de tarefas feito com Flask, com persistencia em arquivo JSON.

## Funcionalidades

- Adicionar tarefas
- Marcar tarefa como concluida
- Excluir tarefa
- Filtrar por status: todas, pendentes e concluidas
- Persistencia local em `tarefas.json`

## Tecnologias

- Python 3
- Flask
- HTML + Jinja2
- CSS

## Como executar

1. Clone o repositorio:
   - `git clone https://github.com/MisleneSouzaSales17/Cursor-gestao_tarefas-.git`
2. Entre na pasta do projeto:
   - `cd gestao_tarefas`
3. (Opcional, recomendado) Crie e ative um ambiente virtual:
   - Windows PowerShell: `python -m venv .venv`
4. Instale as dependencias:
   - `pip install flask`
5. Execute o app:
   - `python app.py`
6. Abra no navegador:
   - `http://127.0.0.1:5000`

## Estrutura

- `app.py`: rotas, logica das tarefas e persistencia JSON
- `templates/index.html`: interface principal com Jinja2
- `static/styles.css`: estilos da aplicacao
- `tarefas.json`: arquivo de dados gerado automaticamente

## Rotas principais

- `GET /`: lista tarefas e aplica filtro por query string (`?filtro=todas|pendentes|concluidas`)
- `POST /adicionar`: adiciona nova tarefa
- `POST /completar/<id>`: marca tarefa como concluida
- `POST /excluir/<id>`: remove tarefa

## Observacoes

- Este projeto usa o servidor de desenvolvimento do Flask.
- Para producao, utilize um servidor WSGI apropriado.
