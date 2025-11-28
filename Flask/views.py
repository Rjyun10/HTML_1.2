from main import app
from flask import render_template

@app.route("/")
def homepage():
    return render_template("homepage.html")

@app.route("/pedido")
def pedidos():
    return render_template("pedido.html")

@app.route("/redes")
def redes():
    return render_template("redes.html")

@app.route("/lancamento")
def lancamento():
    return render_template("lancamento.html")

@app.route("/atendimento")
def atendimento():
    return render_template("atendimento.html")

@app.route("/servico")
def servico():
    return render_template("servico.html")