
# Devolutiva formativa — Atividade 02 da SA

**Estudante:** Helena  
**Turma:** Rio Negrinho — Tarde  
**UC:** Programação de Aplicativos  
**Projeto:** Oficina Mecânica CHN  
**Referência de revisão:** 26/11/2026 — commit `c4b97dfb`

**Capacidades avaliadas:**
- CT6 — Aplicar métodos e técnicas de programação.
- CT7 — Empregar comentários para documentação do código-fonte.

## O que você já desenvolveu

- Criou uma aplicação Flask para gerenciamento de uma oficina mecânica.
- Desenvolveu formulários HTML de cadastro de clientes, veículos e serviços.
- Configurou a pasta de templates e conectou as rotas Flask à interface.
- Implementou a consulta de serviços por placa e o cálculo do total de uma ordem de serviço.
- Organizou o código em rotas e funções, com comentários que explicam a configuração e as principais operações.
- Utilizou CSS para organizar os cartões, formulários e tabelas da página.

## Correções e oportunidades de melhoria

### 1. Reforçar a validação dos dados no Python

Os formulários possuem campos obrigatórios, mas parte das rotas aceita diretamente os valores enviados.

Além disso, um valor de serviço manual inválido é convertido em `0.0`.

**Como melhorar:**

- Utilizar `strip()` para verificar campos vazios.
- Rejeitar valores de serviços inválidos ou negativos.
- Apresentar mensagens de erro ao usuário.
- Confirmar que a placa corresponde a um veículo cadastrado.
- Evitar duplicidade de registros.

Lembre-se de que as validações realizadas no HTML não substituem as validações realizadas no Python.

### 2. Melhorar a organização da interface

O CSS está dentro do arquivo `interface/index.html`, enquanto `interface/style.css` permanece vazio.

**Como melhorar:**

- Mover as regras de estilização para o arquivo `style.css`.
- Configurar o caminho dos arquivos estáticos no Flask.
- Manter o HTML dedicado à estrutura da página.
- Utilizar o método POST nas operações de exclusão, em vez de realizar exclusões por GET.

### 3. Documentar a instalação e o uso

O README ainda corresponde ao modelo genérico da Situação de Aprendizagem.

É necessário documentar:

- Objetivo da Oficina Mecânica CHN.
- Requisitos para execução.
- Instalação do Flask.
- Comando para iniciar o aplicativo.
- Endereço de acesso.
- Sequência de cadastro de clientes, veículos e serviços.
- Funcionalidades e limitações.

#### Instalação

```bash
python -m pip install flask
```

#### Execução

```bash
python codigo/app.py
```

No Mac:

```bash
python3 codigo/app.py
```

#### Acesso

http://127.0.0.1:5000

Informe também que os dados atualmente são mantidos em memória e podem ser perdidos ao reiniciar o aplicativo.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Cadastrar um cliente e um veículo | Registros exibidos na interface |
| Adicionar serviços de R$ 100 e R$ 150 à mesma placa | Demonstrativo com total de R$ 250 |
| Informar um valor negativo | Operação rejeitada após a correção |
| Consultar uma placa inexistente | Mensagem informando que o veículo não foi encontrado |
| Remover um serviço | Listagem e total atualizados |

## Prioridades para a próxima entrega — B4

- [ ] Reforçar as validações dos formulários no Python.
- [ ] Criar o banco de dados.
- [ ] Integrar os cadastros ao banco.
- [ ] Implementar as operações CRUD.
- [ ] Garantir a persistência dos registros.
- [ ] Separar os estilos CSS.
- [ ] Atualizar o README.
- [ ] Registrar os testes realizados.

## Mensagem final

Helena, seu projeto já estabelece uma relação clara entre as páginas HTML, as rotas Flask e as regras de negócio da oficina.

Na próxima etapa, concentre-se na validação das informações, na persistência dos dados e na documentação para que a aplicação se torne mais confiável e fácil de utilizar.

Procure compreender como as informações enviadas pelos formulários são recebidas pelo Python e, posteriormente, armazenadas no banco de dados.

---
