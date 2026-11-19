

# =====================================================
# IMPORTAÇÃO DAS BIBLIOTECAS
# =====================================================

import os
from datetime import date, datetime

from flask import Flask, redirect, render_template, request, url_for


# =====================================================
# CONFIGURAÇÃO DO FLASK
# =====================================================

# Identifica o caminho da pasta onde está o arquivo app.py
pasta_codigo = os.path.dirname(os.path.abspath(__file__))

# Configura o Flask para localizar o arquivo index.html
# dentro da pasta templates
app = Flask(
    __name__,
    template_folder=os.path.join(pasta_codigo, "templates")
)


# =====================================================
# LISTAS PARA ARMAZENAMENTO DOS DADOS
# =====================================================

# Lista de clientes cadastrados
clientes = []

# Lista de veículos cadastrados
veiculos = []

# Lista de ordens de serviço
ordens_servico = []


# =====================================================
# TABELA DE SERVIÇOS DISPONÍVEIS
# =====================================================

# Cada serviço possui um código, nome e valor
tabela_servicos = {
    "1": {
        "nome": "Troca de Óleo e Filtro",
        "valor": 180.00
    },

    "2": {
        "nome": "Alinhamento e Balanceamento",
        "valor": 120.00
    },

    "3": {
        "nome": "Troca de Pastilha de Freio",
        "valor": 250.00
    },

    "4": {
        "nome": "Revisão Geral do Motor",
        "valor": 450.00
    }
}


# =====================================================
# PÁGINA INICIAL E EMISSÃO DA NOTA FISCAL
# =====================================================

@app.route("/")
def home():

    # Recebe a placa informada para gerar a nota fiscal
    placa_nota = request.args.get(
        "placa_nota", ""
    ).strip().upper()

    # Inicialmente, não existe nota fiscal
    nota_fiscal = None

    # Verifica se uma placa foi informada
    if placa_nota:

        # Procura o veículo correspondente à placa
        veiculo = next(
            (
                v for v in veiculos
                if v["placa"] == placa_nota
            ),
            None
        )

        # Busca todos os serviços vinculados à placa
        servicos = [
            s for s in ordens_servico
            if s["placa"] == placa_nota
        ]

        # Calcula o valor total dos serviços
        total = sum(
            s["valor"] for s in servicos
        )

        # Organiza os dados da nota fiscal
        nota_fiscal = {
            "placa": placa_nota,
            "veiculo": veiculo,
            "servicos": servicos,
            "total": total
        }

    # Envia as informações para o arquivo HTML
    return render_template(
        "index.html",
        tabela_servicos=tabela_servicos,
        ordens=ordens_servico,
        clientes=clientes,
        veiculos=veiculos,
        nota_fiscal=nota_fiscal,

        # Envia a data atual para o formulário e a nota
        hoje=date.today().isoformat()
    )


# =====================================================
# CADASTRO DE CLIENTES
# =====================================================

@app.route("/cadastrar_cliente", methods=["POST"])
def cadastrar_cliente():

    # Recebe os dados enviados pelo formulário HTML
    nome = request.form.get(
        "nome", ""
    ).strip()

    cpf = request.form.get(
        "cpf", ""
    ).strip()

    # Verifica se os campos foram preenchidos
    if not nome or not cpf:
        return "Preencha todos os campos do cliente!", 400

    # Verifica se o CPF já está cadastrado
    if any(c["cpf"] == cpf for c in clientes):
        return "Este CPF já está cadastrado!", 400

    # Armazena o cliente na lista
    clientes.append({
        "nome": nome,
        "cpf": cpf
    })

    # Retorna para a página inicial
    return redirect(url_for("home"))


# =====================================================
# CADASTRO DE VEÍCULOS
# =====================================================

@app.route("/cadastrar_veiculo", methods=["POST"])
def cadastrar_veiculo():

    # Recebe as informações do veículo
    placa = request.form.get(
        "placa", ""
    ).strip().upper()

    modelo = request.form.get(
        "modelo", ""
    ).strip()

    dono = request.form.get(
        "dono", ""
    ).strip()

    # Verifica se todos os campos foram preenchidos
    if not placa or not modelo or not dono:
        return "Preencha todos os campos do veículo!", 400

    # Verifica se a placa já está cadastrada
    if any(v["placa"] == placa for v in veiculos):
        return "Este veículo já está cadastrado!", 400

    # Armazena o veículo na lista
    veiculos.append({
        "placa": placa,
        "modelo": modelo,
        "dono": dono
    })

    return redirect(url_for("home"))


# =====================================================
# ADICIONAR SERVIÇO À ORDEM DE SERVIÇO
# =====================================================

@app.route("/adicionar_servico", methods=["POST"])
def adicionar_servico():

    # Recebe a placa do veículo
    placa = request.form.get(
        "placa", ""
    ).strip().upper()

    # Recebe o código do serviço selecionado
    codigo = request.form.get("codigo_servico")

    # Recebe a data informada no formulário HTML
    data_servico = request.form.get(
        "data_servico", ""
    ).strip()

    # Verifica se a placa foi informada
    if not placa:
        return "Informe a placa do veículo!", 400

    # Verifica se a data foi informada
    if not data_servico:
        return "Informe a data do serviço!", 400

    # Valida se a data está no formato correto
    # O formato utilizado é AAAA-MM-DD
    try:
        datetime.strptime(
            data_servico,
            "%Y-%m-%d"
        )

    except ValueError:
        return "Data do serviço inválida!", 400

    # Verifica se o veículo está cadastrado
    veiculo = next(
        (
            v for v in veiculos
            if v["placa"] == placa
        ),
        None
    )

    # Impede adicionar serviços para veículos inexistentes
    if veiculo is None:
        return (
            "Veículo não cadastrado! "
            "Cadastre o veículo primeiro."
        ), 400

    # -------------------------------------------------
    # CADASTRO DE SERVIÇO MANUAL
    # -------------------------------------------------

    if codigo == "manual":

        # Recebe o nome do serviço digitado
        nome = request.form.get(
            "nome_manual", ""
        ).strip()

        # Recebe o valor do serviço
        valor_texto = request.form.get(
            "valor_manual", ""
        ).strip()

        # Verifica se o nome foi informado
        if not nome:
            return "Informe o nome do serviço!", 400

        # Verifica se o valor foi informado
        if not valor_texto:
            return "Informe o valor do serviço!", 400

        # Converte o valor para número
        # Aceita ponto ou vírgula como separador decimal
        try:
            valor = float(
                valor_texto.replace(",", ".")
            )

        except ValueError:
            return "Digite um valor válido para o serviço!", 400

        # Impede valores negativos ou infinitos
        import math

        if not math.isfinite(valor) or valor < 0:
            return "Digite um valor válido e não negativo!", 400

        # Adiciona o serviço manual à lista
        ordens_servico.append({
            "placa": placa,
            "servico": nome,
            "valor": valor,
            "data": data_servico
        })

    # -------------------------------------------------
    # CADASTRO DE SERVIÇO DA TABELA
    # -------------------------------------------------

    elif codigo in tabela_servicos:

        # Localiza o serviço escolhido
        item = tabela_servicos[codigo]

        # Armazena o serviço com nome, valor e data
        ordens_servico.append({
            "placa": placa,
            "servico": item["nome"],
            "valor": item["valor"],
            "data": data_servico
        })

    # Caso o código não exista
    else:
        return "Serviço inválido!", 400

    # Retorna à página inicial após cadastrar
    return redirect(url_for("home"))


# =====================================================
# REMOVER SERVIÇO DA ORDEM DE SERVIÇO
# =====================================================

@app.route("/remover_servico/<int:indice>")
def remover_servico(indice):

    # Verifica se o índice existe na lista
    if 0 <= indice < len(ordens_servico):

        # Remove o serviço selecionado
        ordens_servico.pop(indice)

    # Retorna à página inicial
    return redirect(url_for("home"))


# =====================================================
# INICIALIZAÇÃO DO SISTEMA
# =====================================================

if __name__ == "__main__":

    # Inicia o servidor Flask
    # O sistema ficará disponível no endereço local
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
