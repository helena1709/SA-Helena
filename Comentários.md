
# Devolutiva formativa — Atividade 01 da SA

**Estudante:** Helena  
**Turma:** Rio Negrinho — Tarde  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto escolhido:** Oficina mecânica — Oficina CHN  
**Código analisado:** `codigo/app.py`  
**Referência:** Situação de Aprendizagem nº 1 — *Da Ideia ao Código*

## O que você já conseguiu desenvolver

Helena, você criou uma primeira versão de um sistema de oficina mecânica que reúne cadastro de clientes e veículos, inclusão e remoção de serviços e cálculo do valor total de um atendimento. O projeto apresenta um fluxo de menu compreensível e utiliza conceitos importantes de lógica de programação.

Pontos positivos identificados:

- Organizou um **menu interativo** com opções para as principais operações da oficina.
- Utilizou **listas e dicionários** para armazenar clientes, veículos, serviços e valores.
- Criou uma **tabela de serviços e preços**, evitando solicitar manualmente todos os valores.
- Aplicou **`while`, `if/elif/else`, `for` e `enumerate()`** para controlar menus e apresentar opções.
- Permitiu adicionar mais de um serviço para uma placa e **calcular o total** com base nos serviços registrados.
- Implementou a opção de **remover um serviço** e tratou opções de menu que não existem.

## O que precisa ser corrigido

### 1. Evitar que o programa encerre ao receber entradas inválidas

Na inclusão de um serviço manual, o comando `float(input(...))` tenta converter diretamente o valor digitado. Na remoção de serviços, ocorre o mesmo com `int(input(...))`. Se o usuário informar letras ou um campo vazio, o programa poderá encerrar com `ValueError`.

**Como melhorar:** utilizar `try/except ValueError` nessas conversões, informar o erro e permitir uma nova tentativa. Também é importante recusar valores negativos para serviços.

### 2. Conferir se o veículo está cadastrado antes de abrir a ordem

O programa solicita a placa e permite adicionar serviços sem verificar se ela pertence a um veículo cadastrado. Isso pode gerar atendimentos para placas inexistentes ou digitadas incorretamente.

**Como melhorar:** pesquisar a placa na lista `veiculos` antes de abrir uma ordem de serviço. Se não for encontrada, orientar o usuário a cadastrar o veículo ou corrigir a placa.

### 3. Organizar o código em funções reutilizáveis

As funcionalidades estão concentradas dentro de um único `while True`. Embora o menu esteja funcionando como estrutura inicial, essa organização dificulta a correção de problemas e a inclusão de novas opções.

**Como melhorar:** criar funções com tarefas específicas, como `cadastrar_cliente()`, `cadastrar_veiculo()`, `adicionar_servico()`, `remover_servico()` e `emitir_resumo()`. Depois, utilizar o menu apenas para chamar essas funções.

## Oportunidades de melhoria

### 4. Validar e padronizar as informações digitadas

Nos cadastros, os campos podem ser deixados vazios. A placa também é convertida para letras maiúsculas, mas não passa por uma remoção de espaços com `.strip()`.

**Como melhorar:** usar `.strip()` para limpar as entradas, verificar os campos obrigatórios e impedir cadastros duplicados quando necessário. Considere também verificar o formato das placas e vincular o veículo a um cliente cadastrado, em vez de depender somente do nome digitado.

### 5. Separar melhor as ordens de serviço

Atualmente, cada serviço adicionado é um registro na lista `ordens_servico`, identificado principalmente pela placa. Dessa forma, serviços de atendimentos diferentes do mesmo veículo podem acabar aparecendo juntos no cálculo final.

**Como melhorar:** criar um identificador para cada ordem de serviço e agrupar seus serviços. Assim, será possível diferenciar um atendimento atual de outros realizados no passado.

### 6. Usar uma descrição mais precisa para o documento emitido

A opção de menu **“Emitir Nota Fiscal do Veículo”** imprime uma relação de serviços e o valor total. Esse recurso é útil, mas ainda **não corresponde à emissão de uma nota fiscal oficial**, que exige dados e procedimentos próprios.

**Como melhorar:** por enquanto, utilizar nomes como **“Resumo do atendimento”** ou **“Orçamento/recibo demonstrativo”**, conforme a finalidade da tela.

### 7. Melhorar comentários, documentação e testes

O código tem variáveis com nomes compreensíveis, mas não apresenta funções documentadas nem comentários explicativos sobre regras importantes. O README também permanece predominantemente com orientações gerais da atividade.

**Como melhorar:** atualizar o README com o objetivo da Oficina CHN, instruções de execução e funcionalidades existentes. Ao modularizar o código, adicionar comentários ou docstrings que expliquem regras menos evidentes, sem comentar cada linha simples.

## Testes recomendados

Antes de avançar, execute e registre os seguintes cenários:

1. Cadastrar um cliente e um veículo com dados válidos.
2. Tentar cadastrar informações vazias ou uma placa repetida.
3. Abrir atendimento para uma placa que não foi cadastrada.
4. Adicionar serviços da tabela e um serviço manual com valor válido.
5. Digitar letras ou um valor negativo no preço do serviço manual.
6. Remover um serviço, cancelar a remoção e digitar uma opção inválida.
7. Conferir o total após adicionar e remover serviços.
8. Criar dois atendimentos para o mesmo veículo e verificar se os serviços permanecem separados.

## Prioridades para a próxima versão

1. **Tratar entradas inválidas com `try/except` e validar valores e campos obrigatórios.**
2. **Conferir a existência do veículo antes de registrar serviços.**
3. **Separar as funcionalidades em funções reutilizáveis.**
4. **Organizar os serviços por ordem de atendimento, não apenas pela placa.**
5. **Atualizar o README e registrar os testes executados.**

## Mensagem final

Helena, seu projeto já demonstra que você compreende a utilização de **listas, dicionários, condições, repetições e cálculos** para resolver um problema do cotidiano. A estrutura do menu e a possibilidade de adicionar e remover serviços mostram um bom início para a Oficina CHN.

Seu próximo desafio é tornar o programa mais resistente a erros de digitação e organizar melhor suas funcionalidades. **Continue evoluindo o código por etapas, testando cada mudança e registrando seu progresso no GitHub.** Essas práticas ajudarão você a criar soluções cada vez mais claras e confiáveis.
