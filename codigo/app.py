import os
from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash

# ==============================================================================
# 1. CONFIGURAÇÃO DE PASTAS E INICIALIZAÇÃO DO FLASK
# ==============================================================================
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_pai = os.path.dirname(pasta_atual)


def encontrar_pasta_templates():
    """Procura a pasta que contém o index.html."""
    candidatas = []
    for base in (pasta_atual, pasta_pai):
        for nome in ("templates", "interface", "Interface"):
            candidatas.append(os.path.join(base, nome))

    for pasta in candidatas:
        if os.path.exists(os.path.join(pasta, "index.html")):
            return pasta

    raise FileNotFoundError(
        "index.html não encontrado. Coloque-o em uma destas pastas:\n"
        + "\n".join(candidatas)
    )


app = Flask(__name__, template_folder=encontrar_pasta_templates())

# Chave necessária para o flash() funcionar (guarda a mensagem na sessão)
app.secret_key = "oficina-chn-chave-secreta"

# ==============================================================================
# 2. ARMAZENAMENTO EM MEMÓRIA E TABELA DE PREÇOS
# ==============================================================================
clientes = []        # {"cpf", "nome"}
veiculos = []        # {"placa", "modelo", "cpf_dono", "dono"}
ordens_servico = []  # {"id", "placa", "data", "servico", "valor"}
proximo_id_os = 1

tabela_servicos = {
    "1": {"nome": "Troca de Óleo e Filtro", "valor": 180.00},
    "2": {"nome": "Alinhamento e Balanceamento", "valor": 120.00},
    "3": {"nome": "Troca de Pastilha de Freio", "valor": 250.00},
    "4": {"nome": "Revisão Geral do Motor", "valor": 450.00},
}


def buscar_cliente(cpf):
    return next((c for c in clientes if c["cpf"] == cpf), None)


def buscar_veiculo(placa):
    return next((v for v in veiculos if v["placa"] == placa), None)


# ==============================================================================
# 3. ROTA PRINCIPAL
# ==============================================================================
@app.route("/")
def home():
    hoje = date.today().isoformat()  # formato AAAA-MM-DD

    # Modo edição (/?editar_cliente=CPF ou /?editar_veiculo=PLACA)
    cpf_edit = request.args.get("editar_cliente", "").strip()
    placa_edit = request.args.get("editar_veiculo", "").strip().upper()
    cliente_edicao = buscar_cliente(cpf_edit) if cpf_edit else None
    veiculo_edicao = buscar_veiculo(placa_edit) if placa_edit else None

    # Nota fiscal
    placa_nota = request.args.get("placa_nota", "").strip().upper()
    nota_fiscal = None

    if placa_nota:
        servicos_veiculo = [o for o in ordens_servico if o["placa"] == placa_nota]

        # Avisa qual etapa está faltando antes de emitir a nota
        if not buscar_veiculo(placa_nota):
            flash(
                "Não é possível emitir a nota: este veículo não está cadastrado. "
                "Realize todas as etapas: 1) Cadastrar cliente, "
                "2) Cadastrar veículo, 3) Adicionar serviço.",
                "erro",
            )
        elif not servicos_veiculo:
            flash(
                "Não é possível emitir a nota: nenhum serviço foi adicionado "
                "para este veículo (etapa 3).",
                "erro",
            )
        else:
            nota_fiscal = {
                "placa": placa_nota,
                "veiculo": buscar_veiculo(placa_nota),
                "servicos": servicos_veiculo,
                "total": sum(s["valor"] for s in servicos_veiculo),
            }

    return render_template(
        "index.html",
        tabela_servicos=tabela_servicos,
        clientes=clientes,
        veiculos=veiculos,
        ordens=ordens_servico,
        nota_fiscal=nota_fiscal,
        cliente_edicao=cliente_edicao,
        veiculo_edicao=veiculo_edicao,
        hoje=hoje,
    )


# ==============================================================================
# 4. CLIENTES
# ==============================================================================
@app.route("/cadastrar_cliente", methods=["POST"])
def cadastrar_cliente():
    nome = request.form.get("nome", "").strip()
    cpf = request.form.get("cpf", "").strip()

    if not nome or not cpf:
        flash("Preencha o nome e o CPF do cliente (etapa 1).", "erro")
    elif buscar_cliente(cpf):
        # CPF é PK: não permite duplicado
        flash("Já existe um cliente cadastrado com este CPF.", "erro")
    else:
        clientes.append({"cpf": cpf, "nome": nome})
        flash("Cliente cadastrado! Próxima etapa: cadastrar o veículo.", "sucesso")

    return redirect(url_for("home"))


@app.route("/editar_cliente/<cpf>", methods=["POST"])
def editar_cliente(cpf):
    cliente = buscar_cliente(cpf)
    novo_nome = request.form.get("nome", "").strip()

    if cliente and novo_nome:
        cliente["nome"] = novo_nome
        # Mantém o nome do dono atualizado nos veículos
        for v in veiculos:
            if v["cpf_dono"] == cpf:
                v["dono"] = novo_nome
        flash("Cliente atualizado com sucesso.", "sucesso")
    else:
        flash("Não foi possível editar: informe o nome do cliente.", "erro")

    return redirect(url_for("home"))


@app.route("/excluir_cliente/<cpf>", methods=["POST"])
def excluir_cliente(cpf):
    # Exclui também os veículos do cliente e os serviços desses veículos
    placas = [v["placa"] for v in veiculos if v["cpf_dono"] == cpf]

    ordens_servico[:] = [o for o in ordens_servico if o["placa"] not in placas]
    veiculos[:] = [v for v in veiculos if v["cpf_dono"] != cpf]
    clientes[:] = [c for c in clientes if c["cpf"] != cpf]

    flash("Cliente excluído (veículos e serviços dele também foram removidos).", "sucesso")
    return redirect(url_for("home"))


# ==============================================================================
# 5. VEÍCULOS
# ==============================================================================
@app.route("/cadastrar_veiculo", methods=["POST"])
def cadastrar_veiculo():
    placa = request.form.get("placa", "").strip().upper()
    modelo = request.form.get("modelo", "").strip()
    cpf_dono = request.form.get("cpf_dono", "").strip()
    cliente = buscar_cliente(cpf_dono)

    # Placa é PK e cpf_dono é FK (o cliente precisa existir)
    if not cliente:
        flash("Antes de cadastrar o veículo, cadastre o cliente (etapa 1).", "erro")
    elif not placa or not modelo:
        flash("Preencha a placa e o modelo do veículo (etapa 2).", "erro")
    elif buscar_veiculo(placa):
        flash("Já existe um veículo cadastrado com esta placa.", "erro")
    else:
        veiculos.append({
            "placa": placa,
            "modelo": modelo,
            "cpf_dono": cpf_dono,
            "dono": cliente["nome"],
        })
        flash("Veículo cadastrado! Próxima etapa: adicionar o serviço.", "sucesso")

    return redirect(url_for("home"))


@app.route("/editar_veiculo/<placa>", methods=["POST"])
def editar_veiculo(placa):
    veiculo = buscar_veiculo(placa)
    modelo = request.form.get("modelo", "").strip()
    cliente = buscar_cliente(request.form.get("cpf_dono", "").strip())

    if veiculo and modelo and cliente:
        veiculo["modelo"] = modelo
        veiculo["cpf_dono"] = cliente["cpf"]
        veiculo["dono"] = cliente["nome"]
        flash("Veículo atualizado com sucesso.", "sucesso")
    else:
        flash("Não foi possível editar: confira o modelo e o proprietário.", "erro")

    return redirect(url_for("home"))


@app.route("/excluir_veiculo/<placa>", methods=["POST"])
def excluir_veiculo(placa):
    ordens_servico[:] = [o for o in ordens_servico if o["placa"] != placa]
    veiculos[:] = [v for v in veiculos if v["placa"] != placa]

    flash("Veículo excluído (os serviços dele também foram removidos).", "sucesso")
    return redirect(url_for("home"))


# ==============================================================================
# 6. ORDENS DE SERVIÇO
# ==============================================================================
@app.route("/adicionar_servico", methods=["POST"])
def adicionar_servico():
    global proximo_id_os

    placa = request.form.get("placa", "").strip().upper()
    codigo = request.form.get("codigo_servico")
    data_servico = request.form.get("data_servico") or date.today().isoformat()

    nome = None
    valor = 0.0

    if codigo == "manual":
        nome = request.form.get("nome_manual", "").strip()
        valor_texto = request.form.get("valor_manual", "0").strip().replace(",", ".")
        try:
            valor = float(valor_texto)
        except ValueError:
            valor = 0.0
    elif codigo in tabela_servicos:
        nome = tabela_servicos[codigo]["nome"]
        valor = tabela_servicos[codigo]["valor"]

    # A placa precisa estar cadastrada (FK) e o serviço precisa ter nome
    if not buscar_veiculo(placa):
        flash(
            "Placa não encontrada. Realize as etapas anteriores: "
            "1) Cadastrar cliente e 2) Cadastrar veículo.",
            "erro",
        )
    elif not nome:
        flash("Informe o nome do serviço (etapa 3).", "erro")
    else:
        ordens_servico.append({
            "id": proximo_id_os,
            "placa": placa,
            "data": data_servico,  # AAAA-MM-DD
            "servico": nome,
            "valor": valor,
        })
        proximo_id_os += 1
        flash("Serviço adicionado! Agora você já pode emitir a nota fiscal.", "sucesso")

    return redirect(url_for("home"))


@app.route("/remover_servico/<int:id_servico>", methods=["POST"])
def remover_servico(id_servico):
    ordens_servico[:] = [o for o in ordens_servico if o["id"] != id_servico]
    flash("Serviço removido.", "sucesso")
    return redirect(url_for("home"))


# ==============================================================================
# 7. INICIALIZAÇÃO
# ==============================================================================
if __name__ == "__main__":
    app.run(debug=True)
