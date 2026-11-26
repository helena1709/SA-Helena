# Devolutiva formativa — Atividades 01 e 02 da SA

**Estudante:** Amanda  
**Turma:** Rio Negrinho — Tarde  
**UC:** Programação de Aplicativos  
**Projeto:** Sistema de Gestão e Triagem Hospitalar  
**Referência de revisão:** 26/11/2026 — commit `74b1d9c7`

---

# Atividade 01 — Código-fonte organizado e comentado

## Capacidades avaliadas

- CT3 — Reconhecer especificações técnicas e paradigmas de linguagem de programação.
- CT4 — Aplicar linguagem de programação por meio do ambiente integrado de desenvolvimento (IDE).

## O que você já desenvolveu

- Criou as classes `Paciente`, `Medico` e `Hospital`, aplicando programação orientada a objetos.
- Implementou cadastro de médicos.
- Desenvolveu a triagem de pacientes por prioridade.
- Implementou fila de espera e chamada para atendimento.
- Desenvolveu o registro de alta médica.
- Utilizou funções auxiliares para validar textos obrigatórios e valores inteiros.
- Criou uma exceção personalizada, denominada `ErroHospitalar`, para comunicar violações das regras de negócio.
- Organizou as funcionalidades em métodos, utilizando nomes claros, comentários, docstrings e anotações de tipos.
- Incluiu cinco blocos de testes automatizados.

## Correções e oportunidades de melhoria

### 1. Comprovar o funcionamento dos testes

O código apresenta testes relacionados à duplicidade de CRM, prioridade de atendimento, disponibilidade médica, alta e dados inválidos.

Execute a opção de testes do menu e registre o resultado.

A presença dos testes no código é uma boa prática, mas é necessário demonstrar que passam durante a execução.

### 2. Compreender a programação orientada a objetos

Procure explicar:

- O que é uma classe.
- O que é um objeto.
- Para que serve o método `__init__`.
- Qual é a finalidade do `self`.
- Como as classes `Paciente`, `Medico` e `Hospital` se relacionam.
- Como funciona o método `obter_fila_espera()`.
- Como o sistema determina qual paciente será atendido primeiro.

### 3. Documentar a execução

Acrescente ao README as instruções para executar o programa.

```bash
python codigo/app.py
```

No Mac:

```bash
python3 codigo/app.py
```

Explique também as opções disponíveis no menu do sistema.


# Atividade 02 — Interface do aplicativo

## Capacidades avaliadas

- CT6 — Aplicar métodos e técnicas de programação.
- CT7 — Empregar comentários para documentação do código-fonte.

## O que você já desenvolveu

- Criou uma página HTML com tela de login.
- Desenvolveu formulários de cadastro e triagem.
- Criou um painel com tabelas e informações sobre atendimentos.
- Organizou a interface em arquivos HTML, CSS e JavaScript separados.
- Aplicou estilos para diferenciar informações e organizar as telas.
- Desenvolveu interações, validações e mensagens utilizando JavaScript.
- Implementou controles simulados por perfil de acesso.
- Utilizou comentários no JavaScript e no CSS para identificar as responsabilidades dos blocos de código.

## Correções e oportunidades de melhoria

### 1. Integrar a interface com o Python

Atualmente, a aplicação Python funciona pelo terminal, enquanto a interface utiliza uma implementação própria das regras de negócio em JavaScript.

As duas partes ainda não se comunicam.

**Como melhorar:**

Utilize Flask para disponibilizar as páginas e receber os dados enviados pelos formulários.

Aproveite as classes e funções existentes em Python para processar:

- Cadastro de pacientes.
- Cadastro de médicos.
- Fila de espera.
- Atendimento.
- Alta médica.

A interface deve apresentar as informações processadas pelo back-end, evitando manter duas implementações independentes das mesmas regras de negócio.

### 2. Revisar a autenticação e a segurança

A autenticação e as permissões são simuladas no navegador.

Isso não garante a proteção real das informações.

Além disso, CPF não deve ser utilizado como senha em uma aplicação real.

**Como melhorar:**

- Utilizar somente dados fictícios durante os testes.
- Validar as entradas no servidor.
- Preferir `textContent` para exibir textos fornecidos pelos usuários, evitando interpretar esses dados como HTML.
- Implementar futuramente a autenticação no back-end.
- Proteger adequadamente as senhas.

O projeto é uma simulação educacional e não deve ser utilizado para atendimento ou triagem clínica real.

### 3. Atualizar o README

O arquivo README mantém as orientações gerais da Situação de Aprendizagem, sem explicar suficientemente o sistema desenvolvido.

Acrescente:

- Nome do projeto.
- Objetivo do sistema.
- Tecnologias utilizadas.
- Requisitos para execução.
- Instruções de instalação.
- Instruções para execução.
- Organização das pastas.
- Funcionalidades disponíveis.
- Limitações atuais.

Explique como executar o programa Python e como abrir a interface atual pelo arquivo `interface/index.html`.

Deixe claro que são versões ainda independentes.

Após a integração com Flask, atualize as instruções para refletir o funcionamento real do aplicativo.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Executar a opção 6 no menu Python | Resultado dos cinco blocos de testes exibido |
| Registrar pacientes fictícios com prioridades 3 e 1 | Paciente de prioridade 1 aparece primeiro |
| Informar idade negativa ou nome vazio | Cadastro rejeitado |
| Cadastrar dois médicos com o mesmo CRM | Segundo cadastro rejeitado |
| Realizar um check-in fictício na página HTML | Interface exibe a resposta e o código simulado |
| Testar a integração após implementá-la | Formulários enviam dados para as funções Python |

## Prioridades para a próxima entrega — B4

- [ ] Conectar o HTML ao Python utilizando Flask.
- [ ] Criar o banco de dados.
- [ ] Integrar o cadastro de pacientes e médicos.
- [ ] Implementar as operações CRUD.
- [ ] Garantir a persistência dos registros.
- [ ] Validar os dados recebidos pelo back-end.
- [ ] Atualizar o README.
- [ ] Executar os testes com dados fictícios.
- [ ] Registrar as evidências no GitHub.

## Mensagem final

Amanda, seu código apresenta uma estrutura organizada, com classes, funções, validações e testes automatizados.

A interface também demonstra uma evolução importante na construção do projeto.

O próximo objetivo é transformar essas duas implementações em um único aplicativo, utilizando:

- Python para as regras de negócio.
- Flask para conectar a interface ao back-end.
- HTML e CSS para a interface.
- Banco de dados para a persistência das informações.

É importante que você consiga explicar cada parte do código, demonstrar o funcionamento das funcionalidades e compreender como as tecnologias utilizadas se relacionam.

---
