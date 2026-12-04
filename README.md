# Oficina Mecânica CHN

Sistema web em Flask para gerenciar uma oficina mecânica: cadastro de clientes e veículos, registro de ordens de serviço e emissão de nota fiscal por placa. Resolve o controle manual de quem é dono de qual carro e de quais serviços já foram feitos e cobrados.

> **Nota:** na versão atual do `app.py`, os dados ficam **em memória** (listas Python) e são perdidos ao reiniciar o servidor. O arquivo `oficina.db` (SQLite) existe no projeto, mas **ainda não é usado pelo código** (veja [Banco de dados](#banco-de-dados-oficinadb)).

---

## Como o sistema funciona

### Fluxo de dados

```
Formulário HTML (index.html)
        │  POST
        ▼
Rota Flask (app.py)  ──►  valida a entrada  ──►  altera as listas em memória
        │
        ▼
redirect("/")  ──►  home() lê as listas  ──►  render_template("index.html")
```

Toda ação de escrita é um `POST` que termina redirecionando para `/`. A página inicial renderiza tudo: tabela de preços, clientes, veículos, ordens de serviço, modo de edição e nota fiscal.

### Principais arquivos

| Arquivo | Papel |
|---|---|
| `app.py` | Aplicação Flask completa: rotas, regras de negócio e armazenamento em memória |
| `index.html` | Template único da interface (localizado automaticamente, veja abaixo) |
| `oficina.db` | Banco SQLite com as tabelas `clientes`, `veiculos` e `ordens_servico` (não usado pelo `app.py` atual) |

### Entidades e regras

- **Cliente** (`cpf`, `nome`): o CPF é a chave primária e não pode se repetir.
- **Veículo** (`placa`, `modelo`, `cpf_dono`): a placa é a chave primária (salva em maiúsculas) e o `cpf_dono` deve pertencer a um cliente existente.
- **Ordem de serviço** (`id`, `placa`, `data`, `servico`, `valor`): a placa deve estar cadastrada e o `id` é incremental. Sem data informada, usa a data de hoje.
- **Exclusão em cascata:** excluir um cliente remove seus veículos e os serviços deles; excluir um veículo remove seus serviços.
- **Validação:** entradas inválidas (campos vazios, CPF duplicado, placa ou cliente inexistente) são ignoradas silenciosamente e a página apenas recarrega.

### Tabela de serviços padrão

| Código | Serviço | Valor |
|---|---|---|
| 1 | Troca de Óleo e Filtro | R$ 180,00 |
| 2 | Alinhamento e Balanceamento | R$ 120,00 |
| 3 | Troca de Pastilha de Freio | R$ 250,00 |
| 4 | Revisão Geral do Motor | R$ 450,00 |
| `manual` | Nome e valor digitados pelo usuário | livre |

### Localização do template

O `app.py` procura o `index.html` nas pastas `templates`, `interface` ou `Interface`, primeiro ao lado do `app.py` e depois na pasta pai. Se não encontrar, a aplicação não inicia e lança `FileNotFoundError` listando as pastas testadas.

---

## Tecnologias utilizadas

- **Python** e **Flask** (rotas e templates Jinja2)
- Biblioteca padrão: `os`, `datetime`
- **SQLite** (`oficina.db`, ainda não integrado)

---

## Pré-requisitos

- Python 3 (`python --version`) e `pip`
- Opcional: ambiente virtual (`venv`)

> **Nota:** o projeto enviado não tem `requirements.txt`. A única dependência externa identificada no código é o **Flask**.

---

## Configuração e variáveis de ambiente

Nenhuma é necessária: o código não usa `.env`. A aplicação sobe com `debug=True` (apenas para desenvolvimento) na porta padrão do Flask, 5000.

---

## Passo a passo para rodar

```bash
# 1. Clonar o repositório e entrar na pasta que contém o app.py
git clone <URL_DO_REPOSITORIO>
cd <PASTA_DO_CODIGO>

# 2. (Opcional) Criar e ativar o ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows

# 3. Instalar a dependência
pip install flask

# 4. Iniciar a aplicação (o index.html deve estar em templates/ ou interface/)
python app.py
```

Acesse <http://127.0.0.1:5000>.

---

## Banco de dados (`oficina.db`)

Esquema do arquivo SQLite fornecido:

```sql
CREATE TABLE clientes (
    cpf   TEXT PRIMARY KEY,
    nome  TEXT NOT NULL
);

CREATE TABLE veiculos (
    placa     TEXT PRIMARY KEY,
    modelo    TEXT NOT NULL,
    cpf_dono  TEXT NOT NULL,
    FOREIGN KEY (cpf_dono) REFERENCES clientes (cpf)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE ordens_servico (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    placa    TEXT NOT NULL,
    servico  TEXT NOT NULL,
    valor    REAL NOT NULL,
    data     TEXT NOT NULL,
    FOREIGN KEY (placa) REFERENCES veiculos (placa)
        ON UPDATE CASCADE ON DELETE RESTRICT
);
```

> **Nota:** o esquema usa `ON DELETE RESTRICT` (bloqueia a exclusão), enquanto o `app.py` atual exclui em cascata. Ao integrar o banco, defina qual regra deve valer.

---

## Exemplos de uso

### Rotas

| Método | Rota | Campos / parâmetros |
|---|---|---|
| GET | `/` | Opcionais: `editar_cliente=<cpf>`, `editar_veiculo=<placa>`, `placa_nota=<placa>` |
| POST | `/cadastrar_cliente` | `nome`, `cpf` |
| POST | `/editar_cliente/<cpf>` | `nome` |
| POST | `/excluir_cliente/<cpf>` | — |
| POST | `/cadastrar_veiculo` | `placa`, `modelo`, `cpf_dono` |
| POST | `/editar_veiculo/<placa>` | `modelo`, `cpf_dono` |
| POST | `/excluir_veiculo/<placa>` | — |
| POST | `/adicionar_servico` | `placa`, `codigo_servico` (`1`–`4` ou `manual`), `data_servico`, `nome_manual`, `valor_manual` |
| POST | `/remover_servico/<id>` | — |

### Testando pelo terminal

```bash
# Cadastrar cliente
curl -X POST http://127.0.0.1:5000/cadastrar_cliente \
  --data-urlencode "nome=Maria Silva" --data-urlencode "cpf=12345678900"

# Cadastrar veículo
curl -X POST http://127.0.0.1:5000/cadastrar_veiculo \
  --data-urlencode "placa=ABC1D23" --data-urlencode "modelo=Gol 1.0" \
  --data-urlencode "cpf_dono=12345678900"

# Serviço da tabela (1 = Troca de Óleo e Filtro)
curl -X POST http://127.0.0.1:5000/adicionar_servico \
  --data-urlencode "placa=ABC1D23" --data-urlencode "codigo_servico=1" \
  --data-urlencode "data_servico=2026-12-03"

# Serviço manual (aceita vírgula decimal)
curl -X POST http://127.0.0.1:5000/adicionar_servico \
  --data-urlencode "placa=ABC1D23" --data-urlencode "codigo_servico=manual" \
  --data-urlencode "nome_manual=Troca de lâmpada" --data-urlencode "valor_manual=35,50"
```

Depois, abra no navegador:

- `http://127.0.0.1:5000/?placa_nota=ABC1D23`: nota fiscal do veículo, com o total.
- `http://127.0.0.1:5000/?editar_cliente=12345678900`: modo de edição do cliente.

> **Nota:** não há autenticação nem credenciais padrão.
