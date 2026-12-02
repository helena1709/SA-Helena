# =====================================================
# IMPORTAÇÃO DAS BIBLIOTECAS
# =====================================================

import math
import os
import sqlite3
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
# BANCO DE DADOS (SQLite)
# =====================================================

# O banco é um arquivo (oficina.db) criado na mesma pasta do app.py.
# Como os dados ficam gravados nesse arquivo, eles continuam
# existindo depois de fechar e abrir o programa novamente.
CAMINHO_BANCO = os.path.join(pasta_codigo, "oficina.db")


def conectar():
    """Abre uma conexão com o banco de dados."""
    conn = sqlite3.connect(CAMINHO_BANCO)

    # Permite acessar as colunas pelo nome
    conn.row_factory = sqlite3.Row

    # Ativa as chaves estrangeiras (no SQLite vêm desligadas)
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def consultar(sql, parametros=(), um=False):
    """Executa um SELECT e devolve dicionário(s)."""
    conn = conectar()

    try:
        cursor = conn.execute(sql, parametros)

        if um:
            linha = cursor.fetchone()
            return dict(linha) if linha else None

        return [dict(linha) for linha in cursor.fetchall()]

    finally:
        conn.close()


def executar(sql, parametros=()):
    """Executa INSERT, UPDATE ou DELETE e grava (commit)."""
    conn = conectar()

    try:
        # O "with" faz commit se der certo e rollback se der erro
        with conn:
            conn.execute(sql, parametros)

    finally:
        conn.close()


def criar_tabelas():
    """Cria as tabelas caso ainda não existam."""
    conn = conectar()

    try:
        with conn:
            conn.executescript("""

                -- TABELA CLIENTES
                -- PK: cpf
                CREATE TABLE IF NOT EXISTS clientes (
                    cpf   TEXT PRIMARY KEY,
                    nome  TEXT NOT NULL
                );

                -- TABELA VEÍCULOS
                -- PK: placa
                -- FK: cpf_dono -> clientes(cpf)
                CREATE TABLE IF NOT EXISTS veiculos (
                    placa     TEXT PRIMARY KEY,
                    modelo    TEXT NOT NULL,
                    cpf_dono  TEXT NOT NULL,
                    FOREIGN KEY (cpf_dono)
                        REFERENCES clientes (cpf)
                        ON UPDATE CASCADE
                        ON DELETE RESTRICT
                );

                -- TABELA ORDENS DE SERVIÇO
                -- PK: id (gerado automaticamente)
                -- FK: placa -> veiculos(placa)
                CREATE TABLE IF NOT EXISTS ordens_servico (
                    id       INTEGER PRIMARY KEY AUTOINCREMENT,
                    placa    TEXT NOT NULL,
                    servico  TEXT NOT NULL,
                    valor    REAL NOT NULL,
                    data     TEXT NOT NULL,
                    FOREIGN KEY (placa)
                        REFERENCES veiculos (placa)
                        ON UPDATE CASCADE
                        ON DELETE RESTRICT
                );

            """)

    finally:
        conn.close()


# Cria as tabelas assim que o sistema é carregado
criar_tabelas()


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
# PÁGINA INICIAL (CONSULTAS) E NOTA FISCAL
# =====================================================

@app.route("/")
def home():

    # Recebe a placa informada para gerar a nota fiscal
    placa_nota = request.args.get(
        "placa_nota", ""
    ).strip().upper()

    # Parâmetros que ativam o modo de edição
    cpf_editar = request.args.get("editar_cliente", "").strip()
    placa_editar = request.args.get("editar_veiculo", "").strip().upper()

    # ---------------- CONSULTAS (READ) ----------------

    clientes = consultar(
        "SELECT cpf, nome FROM clientes ORDER BY nome"
    )

    veiculos = consultar(
        """
        SELECT v.placa, v.modelo, v.cpf_dono, c.nome AS dono
        FROM veiculos v
        JOIN clientes c ON c.cpf = v.cpf_dono
        ORDER BY v.placa
        """
    )

    ordens = consultar(
        "SELECT id, placa, servico, valor, data "
        "FROM ordens_servico ORDER BY data, id"
    )

    # Cliente / veículo que está sendo editado (se houver)
    cliente_edicao = None
    if cpf_editar:
        cliente_edicao = consultar(
            "SELECT cpf, nome FROM clientes WHERE cpf = ?",
            (cpf_editar,),
            um=True
        )

    veiculo_edicao = None
    if placa_editar:
        veiculo_edicao = consultar(
            "SELECT placa, modelo, cpf_dono FROM veiculos WHERE placa = ?",
            (placa_editar,),
            um=True
        )

    # ---------------- NOTA FISCAL ----------------

    # Inicialmente, não existe nota fiscal
    nota_fiscal = None

    # Verifica se uma placa foi informada
    if placa_nota:

        # Procura o veículo (com o nome do dono) pela placa
        veiculo = consultar(
            """
            SELECT v.placa, v.modelo, c.nome AS dono
            FROM veiculos v
            JOIN clientes c ON c.cpf = v.cpf_dono
            WHERE v.placa = ?
            """,
            (placa_nota,),
            um=True
        )

        # Busca todos os serviços vinculados à placa
        servicos = consultar(
            "SELECT id, servico, valor, data "
            "FROM ordens_servico WHERE placa = ? ORDER BY data, id",
            (placa_nota,)
        )

        # Calcula o valor total dos serviços
        total = sum(s["valor"] for s in servicos)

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
        ordens=ordens,
        clientes=clientes,
        veiculos=veiculos,
        nota_fiscal=nota_fiscal,
        cliente_edicao=cliente_edicao,
        veiculo_edicao=veiculo_edicao,

        # Envia a data atual para o formulário e a nota
        hoje=date.today().isoformat()
    )


# =====================================================
# CLIENTES - CREATE
# =====================================================

@app.route("/cadastrar_cliente", methods=["POST"])
def cadastrar_cliente():

    nome = request.form.get("nome", "").strip()
    cpf = request.form.get("cpf", "").strip()

    # Verifica se os campos foram preenchidos
    if not nome or not cpf:
        return "Preencha todos os campos do cliente!", 400

    # Verifica se o CPF já está cadastrado (a PK não pode repetir)
    if consultar("SELECT 1 FROM clientes WHERE cpf = ?", (cpf,), um=True):
        return "Este CPF já está cadastrado!", 400

    # Grava o cliente no banco
    executar(
        "INSERT INTO clientes (cpf, nome) VALUES (?, ?)",
        (cpf, nome)
    )

    return redirect(url_for("home"))


# =====================================================
# CLIENTES - UPDATE
# =====================================================

@app.route("/editar_cliente/<cpf>", methods=["POST"])
def editar_cliente(cpf):

    nome = request.form.get("nome", "").strip()

    if not nome:
        return "Informe o nome do cliente!", 400

    # Confere se o cliente existe
    if not consultar("SELECT 1 FROM clientes WHERE cpf = ?", (cpf,), um=True):
        return "Cliente não encontrado!", 404

    # A PK (cpf) identifica o registro; só o nome é alterado
    executar(
        "UPDATE clientes SET nome = ? WHERE cpf = ?",
        (nome, cpf)
    )

    return redirect(url_for("home"))


# =====================================================
# CLIENTES - DELETE
# =====================================================

@app.route("/excluir_cliente/<cpf>", methods=["POST"])
def excluir_cliente(cpf):

    try:
        executar("DELETE FROM clientes WHERE cpf = ?", (cpf,))

    except sqlite3.IntegrityError:
        # A FK impede excluir cliente que ainda tem veículos
        return (
            "Não é possível excluir: este cliente possui "
            "veículos cadastrados. Exclua os veículos primeiro."
        ), 400

    return redirect(url_for("home"))


# =====================================================
# VEÍCULOS - CREATE
# =====================================================

@app.route("/cadastrar_veiculo", methods=["POST"])
def cadastrar_veiculo():

    placa = request.form.get("placa", "").strip().upper()
    modelo = request.form.get("modelo", "").strip()
    cpf_dono = request.form.get("cpf_dono", "").strip()

    # Verifica se todos os campos foram preenchidos
    if not placa or not modelo or not cpf_dono:
        return "Preencha todos os campos do veículo!", 400

    # Verifica se o dono é um cliente cadastrado
    if not consultar(
        "SELECT 1 FROM clientes WHERE cpf = ?", (cpf_dono,), um=True
    ):
        return "Cliente proprietário não encontrado!", 400

    # Verifica se a placa já está cadastrada
    if consultar("SELECT 1 FROM veiculos WHERE placa = ?", (placa,), um=True):
        return "Este veículo já está cadastrado!", 400

    executar(
        "INSERT INTO veiculos (placa, modelo, cpf_dono) VALUES (?, ?, ?)",
        (placa, modelo, cpf_dono)
    )

    return redirect(url_for("home"))


# =====================================================
# VEÍCULOS - UPDATE
# =====================================================

@app.route("/editar_veiculo/<placa>", methods=["POST"])
def editar_veiculo(placa):

    modelo = request.form.get("modelo", "").strip()
    cpf_dono = request.form.get("cpf_dono", "").strip()

    if not modelo or not cpf_dono:
        return "Preencha todos os campos do veículo!", 400

    if not consultar("SELECT 1 FROM veiculos WHERE placa = ?", (placa,), um=True):
        return "Veículo não encontrado!", 404

    try:
        executar(
            "UPDATE veiculos SET modelo = ?, cpf_dono = ? WHERE placa = ?",
            (modelo, cpf_dono, placa)
        )

    except sqlite3.IntegrityError:
        return "Cliente proprietário não encontrado!", 400

    return redirect(url_for("home"))


# =====================================================
# VEÍCULOS - DELETE
# =====================================================

@app.route("/excluir_veiculo/<placa>", methods=["POST"])
def excluir_veiculo(placa):

    try:
        executar("DELETE FROM veiculos WHERE placa = ?", (placa,))

    except sqlite3.IntegrityError:
        # A FK impede excluir veículo que ainda tem serviços
        return (
            "Não é possível excluir: este veículo possui "
            "serviços registrados. Remova os serviços primeiro."
        ), 400

    return redirect(url_for("home"))


# =====================================================
# ORDENS DE SERVIÇO - CREATE
# =====================================================

@app.route("/adicionar_servico", methods=["POST"])
def adicionar_servico():

    placa = request.form.get("placa", "").strip().upper()
    codigo = request.form.get("codigo_servico")
    data_servico = request.form.get("data_servico", "").strip()

    if not placa:
        return "Informe a placa do veículo!", 400

    if not data_servico:
        return "Informe a data do serviço!", 400

    # Valida o formato da data (AAAA-MM-DD)
    try:
        datetime.strptime(data_servico, "%Y-%m-%d")

    except ValueError:
        return "Data do serviço inválida!", 400

    # Impede adicionar serviços para veículos inexistentes
    if not consultar("SELECT 1 FROM veiculos WHERE placa = ?", (placa,), um=True):
        return (
            "Veículo não cadastrado! "
            "Cadastre o veículo primeiro."
        ), 400

    # ---------------- SERVIÇO MANUAL ----------------

    if codigo == "manual":

        nome = request.form.get("nome_manual", "").strip()
        valor_texto = request.form.get("valor_manual", "").strip()

        if not nome:
            return "Informe o nome do serviço!", 400

        if not valor_texto:
            return "Informe o valor do serviço!", 400

        # Aceita ponto ou vírgula como separador decimal
        try:
            valor = float(valor_texto.replace(",", "."))

        except ValueError:
            return "Digite um valor válido para o serviço!", 400

        # Impede valores negativos ou infinitos
        if not math.isfinite(valor) or valor < 0:
            return "Digite um valor válido e não negativo!", 400

    # ---------------- SERVIÇO DA TABELA ----------------

    elif codigo in tabela_servicos:

        item = tabela_servicos[codigo]
        nome = item["nome"]
        valor = item["valor"]

    else:
        return "Serviço inválido!", 400

    executar(
        "INSERT INTO ordens_servico (placa, servico, valor, data) "
        "VALUES (?, ?, ?, ?)",
        (placa, nome, valor, data_servico)
    )

    return redirect(url_for("home"))


# =====================================================
# ORDENS DE SERVIÇO - DELETE
# =====================================================

# Agora a exclusão usa o id (PK) do serviço, e não a posição
# na lista. Por segurança, a exclusão é feita via POST.
@app.route("/remover_servico/<int:id_servico>", methods=["POST"])
def remover_servico(id_servico):

    executar("DELETE FROM ordens_servico WHERE id = ?", (id_servico,))

    return redirect(url_for("home"))


# =====================================================
# INICIALIZAÇÃO DO SISTEMA
# =====================================================

if __name__ == "__main__":

    # Inicia o servidor Flask
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )