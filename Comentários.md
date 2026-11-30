
# Devolutiva formativa — Atividade 02 da SA

**Estudante:** Helena  
**Turma:** Rio Negrinho — Tarde  
**UC:** Programação de Aplicativos  
**Projeto:** Oficina Mecânica CHN  
**Referência da avaliação:** 26/11/2026  

## Pontos positivos

- Desenvolvimento de uma aplicação web utilizando Flask.
- Integração entre Python e HTML.
- Criação de formulários para cadastro de clientes.
- Cadastro de veículos e serviços.
- Consulta de serviços associados à placa do veículo.
- Cálculo dos valores das ordens de serviço.
- Utilização de CSS para organização visual.
- Separação das funcionalidades em rotas e funções.
- Utilização de comentários explicativos no código Python.

## Correções e oportunidades de melhoria

### 1. Melhorar a validação dos dados

Algumas informações recebidas pelos formulários são armazenadas diretamente pelo Python.

Além disso, valores inválidos de serviços podem ser convertidos para `0.0`, permitindo o registro de informações incorretas.

**Sugestões de melhoria:**

- Impedir o cadastro de campos vazios.
- Rejeitar valores negativos.
- Validar o preenchimento da placa.
- Verificar se o veículo está cadastrado antes de adicionar serviços.
- Impedir registros duplicados.
- Apresentar mensagens de erro compreensíveis.

As validações realizadas pelo HTML não substituem as validações do Python.

### 2. Organizar os arquivos da interface

O CSS está inserido diretamente no arquivo HTML.

Embora essa abordagem funcione, separar os arquivos facilita a manutenção e a reutilização do código.

Organização sugerida:

    projeto/
        codigo/
            app.py
        interface/
            index.html
        static/
            style.css
        README.md

Configure o Flask para localizar corretamente as pastas utilizadas pelo projeto.

### 3. Melhorar as operações de exclusão

A remoção de serviços utiliza uma rota acessada pelo método GET.

O ideal é utilizar POST para operações que modificam ou excluem informações.

Também é importante validar se o registro existe antes de realizar a exclusão.

### 4. Integrar o banco de dados

Os registros atualmente são mantidos em listas na memória do Python.

Ao encerrar a aplicação, essas informações podem ser perdidas.

Utilize SQLite para armazenar:

- Clientes.
- Veículos.
- Serviços.
- Ordens de serviço.

Implemente as operações CRUD em pelo menos uma dessas entidades.

### 5. Atualizar o README

O arquivo deve explicar como outro usuário pode instalar, executar e utilizar o sistema.

Inclua:

- Objetivo da Oficina Mecânica CHN.
- Nome do autor.
- Tecnologias utilizadas.
- Requisitos de instalação.
- Comandos de execução.
- Funcionalidades disponíveis.
- Organização dos arquivos.
- Limitações conhecidas.

#### Instalação

    python -m pip install flask

#### Execução

    python codigo/app.py

No Mac:

    python3 codigo/app.py

#### Acesso pelo navegador

    http://127.0.0.1:5000

Atualize essas instruções caso a estrutura do projeto seja modificada.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Cadastrar um cliente | Cliente registrado corretamente |
| Cadastrar um veículo | Veículo disponível para consulta |
| Adicionar serviços de R$ 100 e R$ 150 | Total de R$ 250 |
| Informar valor negativo | Operação rejeitada após correção |
| Consultar placa inexistente | Mensagem informando que o veículo não existe |
| Excluir um serviço | Atualização da listagem e do total |
| Reiniciar após integração com SQLite | Registros preservados |

## Checklist para a entrega final

- [ ] Melhorar as validações no Python.
- [ ] Organizar os arquivos HTML e CSS.
- [ ] Revisar as operações de exclusão.
- [ ] Integrar o banco de dados.
- [ ] Implementar as operações CRUD.
- [ ] Garantir a persistência dos dados.
- [ ] Atualizar o README.
- [ ] Executar e registrar os testes.
- [ ] Publicar as alterações no GitHub.

## Mensagem final

Helena, seu projeto apresenta uma evolução importante na integração entre a interface e o código Python.

As funcionalidades desenvolvidas são coerentes com a proposta de gerenciamento de uma oficina mecânica.

Para a entrega final, concentre-se na validação dos dados, na integração com o banco de dados e na documentação.

Procure garantir que outra pessoa consiga instalar, executar e utilizar a aplicação seguindo apenas as instruções disponibilizadas no repositório.

