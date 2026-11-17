
clientes = []
veiculos = []
ordens_servico = []


tabela_servicos = {
    "1": {"nome": "Troca de Óleo e Filtro", "valor": 180.00},
    "2": {"nome": "Alinhamento e Balanceamento", "valor": 120.00},
    "3": {"nome": "Troca de Pastilha de Freio", "valor": 250.00},
    "4": {"nome": "Revisão Geral do Motor", "valor": 450.00}
}

while True:
    print("\n=== OFICINA MECÂNICA CHN ===")
    print("1 - Cadastrar Cliente")
    print("2 - Cadastrar Veículo")
    print("3 - Abrir Ordem de Serviço")
    print("4 - Remover Serviço da Ordem")
    print("5 - Emitir Nota Fiscal do Veículo")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

   
    if opcao == "1":
        nome = input("Nome do cliente: ")
        cpf = input("CPF: ")
        clientes.append({"nome": nome, "cpf": cpf})
        print("Cliente cadastrado com sucesso!")

    
    elif opcao == "2":
        placa = input("Placa do carro: ").upper()
        modelo = input("Modelo do carro: ")
        dono = input("Nome do dono: ")
        veiculos.append({"placa": placa, "modelo": modelo, "dono": dono})
        print("Veículo cadastrado com sucesso!")

    
    elif opcao == "3":
        placa = input("Placa do carro para conserto: ").upper()
        
        while True:
            print(f"\n--- ADICIONAR SERVIÇOS (PLACA: {placa}) ---")
            for codigo, item in tabela_servicos.items():
                print(f"{codigo} - {item['nome']} (R$ {item['valor']:.2f})")
            print("5 - Outro serviço (Digitar manualmente)")
            print("0 - Concluir Ordem de Serviço")
                
            escolha = input("Escolha o número do serviço (ou 0 para finalizar): ")
            
            if escolha == "0":
                print(f"Ordem de Serviço da placa {placa} finalizada!")
                break
                
            elif escolha in tabela_servicos:
                servico_escolhido = tabela_servicos[escolha]
                ordens_servico.append({
                    "placa": placa,
                    "servico": servico_escolhido["nome"],
                    "valor": servico_escolhido["valor"]
                })
                print(f"+ '{servico_escolhido['nome']}' adicionado!")
                
            elif escolha == "5":
                nome_manual = input("Digite o nome do serviço: ")
                valor_manual = float(input("Digite o valor do serviço (R$): "))
                ordens_servico.append({
                    "placa": placa,
                    "servico": nome_manual,
                    "valor": valor_manual
                })
                print(f"+ '{nome_manual}' adicionado!")
                
            else:
                print("Código inválido! Tente novamente.")

   
    elif opcao == "4":
        placa_busca = input("Digite a placa do veículo: ").upper()
        
        
        servicos_do_carro = [os for os in ordens_servico if os["placa"] == placa_busca]
        
        if not servicos_do_carro:
            print("Nenhum serviço encontrado para esta placa.")
        else:
            print(f"\n--- SERVIÇOS DA PLACA {placa_busca} ---")
            for i, item in enumerate(servicos_do_carro, start=1):
                print(f"{i} - {item['servico']} (R$ {item['valor']:.2f})")
            print("0 - Cancelar")
            
            num = int(input("Digite o número do serviço que deseja remover: "))
            
            if 1 <= num <= len(servicos_do_carro):
                item_removido = servicos_do_carro[num - 1]
                ordens_servico.remove(item_removido)
                print(f"Serviço '{item_removido['servico']}' removido com sucesso!")
            elif num == 0:
                print("Operação cancelada.")
            else:
                print("Número inválido!")

    elif opcao == "5":
        placa_busca = input("Digite a placa do veículo para finalizar a conta: ").upper()
        total = 0.0
        encontrou = False

        print("\n========================================")
        print("        NOTA FISCAL - OFICINA CHN          ")
        print("========================================")
        print(f"VEÍCULO PLACA: {placa_busca}")
        print("----------------------------------------")

        for os in ordens_servico:
            if os["placa"] == placa_busca:
                print(f"- {os['servico']:<28} R$ {os['valor']:>7.2f}")
                total += os["valor"]
                encontrou = True

        print("----------------------------------------")
        if encontrou:
            print(f"VALOR TOTAL A PAGAR:         R$ {total:>7.2f}")
        else:
            print("Nenhum serviço encontrado para esta placa.")
        print("========================================")

    
    elif opcao == "0":
        print("saindo do sistema da oficina CHN!!")
        break

    else:
        print("Opção inválida! Tente novamente.")
    