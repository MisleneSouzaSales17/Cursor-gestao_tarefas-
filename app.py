import json

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Estado simples em memoria para o projeto inicial.
tarefas = []
proximo_id = 1


def salvar_dado():
    with open("tarefas.json", "w", encoding="utf-8") as f:
        json.dump({"proximo_id": proximo_id, "tarefas": tarefas}, f, ensure_ascii=False, indent=2)


def carregar_dado():
    global proximo_id, tarefas

    try:
        with open("tarefas.json", "r", encoding="utf-8") as f:
            dado = json.load(f)
        tarefas = dado.get("tarefas", [])
        proximo_id = dado.get("proximo_id", 1)
    except (FileNotFoundError, json.JSONDecodeError):
        # Se nao existir ou estiver corrompido, inicia vazio.
        tarefas = []
        proximo_id = 1
        pass


def adicionar_tarefa(texto):
    global proximo_id

    texto_limpo = texto.strip()
    if not texto_limpo:
        return None

    tarefa = {"id": proximo_id, "texto": texto_limpo, "feito": False}
    tarefas.append(tarefa)
    proximo_id += 1
    salvar_dado()
    return tarefa


def completar_tarefa(id):
    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["feito"] = True
            salvar_dado()
            return True
    return False


def excluir_tarefa(id):
    for i, tarefa in enumerate(tarefas):
        if tarefa["id"] == id:
            tarefas.pop(i)
            salvar_dado()
            return True
    return False


carregar_dado()


@app.route("/")
def home():
    filtro = request.args.get("filtro", "todas")

    if filtro == "pendentes":
        tarefas_filtradas = [t for t in tarefas if not t["feito"]]
    elif filtro == "concluidas":
        tarefas_filtradas = [t for t in tarefas if t["feito"]]
    else:
        filtro = "todas"
        tarefas_filtradas = tarefas

    return render_template("index.html", tarefas=tarefas_filtradas, filtro_atual=filtro)


@app.route("/adicionar", methods=["POST"])
def adicionar():
    texto = request.form.get("texto", "")
    adicionar_tarefa(texto)
    return redirect(url_for("home"))


@app.route("/completar/<int:id>", methods=["POST"])
def completar(id):
    completar_tarefa(id)
    return redirect(url_for("home", filtro=request.args.get("filtro", "todas")))


@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    excluir_tarefa(id)
    return redirect(url_for("home", filtro=request.args.get("filtro", "todas")))


if __name__ == "__main__":
    app.run(debug=True)
