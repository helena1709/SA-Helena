import os
from flask import Flask, render_template, request, redirect, url_for

# ==============================================================================
# 1. CONFIGURAÇÃO DE PASTAS E INICIALIZAÇÃO DO FLASK
# ==============================================================================
# Caminho da pasta onde o app.py está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))

# Procura a pasta 'interface' dentro da pasta atual OU na pasta pai (um nível acima)
if os.path.exists(os.path.join(pasta_atual, "interface")):
    pasta_interface = os.path.join(pasta_atual, "interface")
else:
    pasta_interface = os.path.join(os.path.dirname(pasta_atual), "interface")

# Inicializa o aplicativo Flask apontando para a pasta 'interface'
app = Flask(__name__, template_folder=pasta_interface)

# ==============================================================================
# 2. ARMAZENAMENTO TEMPORÁRIO (EM MEMÓRIA) E TABELA DE PREÇOS
# ==============================================================================
clientes = []
veiculos = []
ordens_servico = []

# Dicionário com os serviços padrão oferecidos pela oficina
tabela_servicos = {
    "1": {"nome": "Troca de Óleo e Filtro", "valor": 180.00},
    "2": {"nome": "Alinhamento e Balanceamento", "valor": 120.00},
    "3": {"nome": "Troca de Pastilha de Freio", "valor": 250.00},
    "4": {"nome": "Revisão Geral do Motor", "valor": 450.00},
}


# ==============================================================================
# 3. ROTA PRINCIPAL (EXIBE A PÁGINA E GERA A NOTA FISCAL)
# ==============================================================================
@app.route("/")
def home():
    # Verifica se o usuário pesquisou alguma placa no formulário "5. Emitir Nota Fiscal"
    placa_nota = request.args.get("placa_nota", "").strip().upper()
    nota_fiscal = None  # Começa vazio caso nenhuma nota tenha sido solicitada

    # Se uma placa foi digitada na busca da nota fiscal:
    if placa_nota:
        # 1. Procura o veículo cadastrado com essa placa (retorna None se não achar)
        veiculo_encontrado = next(
            (v for v in veiculos if v["placa"] == placa_nota), None
        )

        # 2. Filtra todas as ordens de serviço registradas para essa placa
        servicos_veiculo = [
            os_item for os_item in ordens_servico if os_item["placa"] == placa_nota
        ]

        # 3. Soma o valor de todos os serviços encontrados para esse veículo
        total_pagar = sum(item["valor"] for item in servicos_veiculo)

        # 4. Monta o dicionário 'nota_fiscal' no formato esperado pelo index.html
        nota_fiscal = {
            "placa": placa_nota,
            "veiculo": veiculo_encontrado,
            "servicos": servicos_veiculo,
            "total": total_pagar
        }

    # Renderiza o index.html enviando todas as variáveis necessárias
    return render_template(
        "index.html",
        tabela_servicos=tabela_servicos,
        clientes=clientes,
        veiculos=veiculos,
        ordens=ordens_servico,
        nota_fiscal=nota_fiscal
    )


# ==============================================================================
# 4. ROTAS DE CADASTRO E MANIPULAÇÃO DE DADOS
# ==============================================================================

# Cadastrar cliente
@app.route("/cadastrar_cliente", methods=["POST"])
def cadastrar_cliente():
    nome = request.form.get("nome")
    cpf = request.form.get("cpf")

    clientes.append({
        "nome": nome,
        "cpf": cpf
    })

    # Redireciona de volta para a página inicial após salvar
    return redirect(url_for("home"))


# Cadastrar veículo
@app.route("/cadastrar_veiculo", methods=["POST"])
def cadastrar_veiculo():
    # Converte a placa para maiúsculas e remove espaços extras
    placa = request.form.get("placa", "").strip().upper()
    modelo = request.form.get("modelo")
    dono = request.form.get("dono")

    veiculos.append({
        "placa": placa,
        "modelo": modelo,
        "dono": dono
    })

    return redirect(url_for("home"))


# Adicionar serviço à Ordem de Serviço
@app.route("/adicionar_servico", methods=["POST"])
def adicionar_servico():
    placa = request.form.get("placa", "").strip().upper()
    codigo = request.form.get("codigo_servico")

    # Caso o usuário tenha escolhido "Outro serviço (Digitar manualmente)"
    if codigo == "manual":
        nome = request.form.get("nome_manual")

        # Troca vírgula por ponto para aceitar valores como "150,50"
        valor_texto = request.form.get("valor_manual", "0").strip().replace(",", ".")

        # Converte para número decimal com segurança (assume 0.0 se digitar algo inválido)
        try:
            valor = float(valor_texto)
        except ValueError:
            valor = 0.0

        ordens_servico.append({
            "placa": placa,
            "servico": nome,
            "valor": valor
        })

    # Caso tenha escolhido um serviço pré-cadastrado da tabela
    elif codigo in tabela_servicos:
        item = tabela_servicos[codigo]

        ordens_servico.append({
            "placa": placa,
            "servico": item["nome"],
            "valor": item["valor"]
        })

    return redirect(url_for("home"))


# Remover serviço da lista pelo índice (posição na lista)
@app.route("/remover_servico/<int:indice>")
def remover_servico(indice):
    # Garante que o índice existe antes de remover para evitar erro
    if 0 <= indice < len(ordens_servico):
        ordens_servico.pop(indice)

    return redirect(url_for("home"))


# ==============================================================================
# 5. INICIALIZAÇÃO DO SERVIDOR
# ==============================================================================
if __name__ == "__main__":
    # debug=True reinicia o servidor automaticamente sempre que você salvar o código
    app.run(debug=True)