from services.produtos_services import cadastrar_produto, buscar_produto
from services.vendas_services import efetuar_venda, buscar_venda
from services.user_services import insert_user, buscar_cliente_por_cpf
from services.funcionarios_services import insert_funcionario

def panel(nome_funcionario, id_funcionario):
    while True:
        print(f"\nBem-vindo {nome_funcionario}")
        print("O que deseja fazer?\n1 - Cadastrar Novo Veículo\n2 - Verificar Informações do Veículo\n3 - Efetuar Venda\n4 - Verificar Venda\n5 - Cadastrar Novo Funcionário\n6 - Sair")
        opcao = input("Digite a opção: ")
        if opcao == "1":
            print("\nCadastro de Veículo: ")
            chassi = input("Chassi: ")
            id_concessionaria = int(input("ID da Concessionária: "))
            nome = input("Nome do Veículo: ")
            modelo = input("Modelo: ")
            cor = input("Cor: ")
            procedencia = input("Procedência (Nacional/Importado): ")
            ano = int(input("Ano: "))
            valor = float(input("Valor: "))
            cadastrar_produto(chassi, id_concessionaria, nome, modelo, cor, procedencia, ano, valor)
        elif opcao == "2":
            print("\nBuscar Veículo: ")
            chassi_busca = input("Digite o Chassi do veículo: ")
            produto = buscar_produto(chassi_busca)
            if produto:
                print(f"Chassi: {produto[0]} | Nome: {produto[2]} | Modelo: {produto[3]} | Cor: {produto[4]} | Status: {produto[8]} | Valor: {produto[7]}")
            else:
                print("Veículo não encontrado.")
        elif opcao == "3":
            print("\nEfetuar Nova Venda: ")
            cpf_cliente = input("CPF do Cliente: ")
            cliente = buscar_cliente_por_cpf(cpf_cliente)
            if cliente:
                id_cliente = cliente[0]
            else:
                print("Cliente não encontrado! Preencha os dados abaixo para cadastrá-lo antes da venda:")
                nome = input("Nome: ")
                telefone = input("Telefone: ")
                email = input("E-mail: ")
                senha = input("Senha: ")
                id_cliente = insert_user(nome, telefone, email, senha, cpf_cliente)
            chassi = input("Chassi do Veículo: ")
            efetuar_venda(id_funcionario, id_cliente, chassi)
        elif opcao == "4":
            print("\nVerificar Status da Venda: ")
            id_venda_busca = int(input("Digite o ID da Venda: "))
            venda = buscar_venda(id_venda_busca)
            if venda:
                print(f"ID Venda: {venda[0]} | ID Funcionário: {venda[1]} | ID Cliente: {venda[2]} | Chassi: {venda[3]} | Data: {venda[4]}")
            else:
                print("Venda não encontrada.")
        elif opcao == "5":
            print("\nCadastro de Veículo: ")
            id_concessionaria = int(input("ID da Concessionária: "))
            nome = input("Nome do Funcionário: ")
            telefone = input("Telefone: ")
            cargo = input("Cargo: ")
            salario = float(input("Salário: "))
            escolaridade = input("Escolaridade: ")
            insert_funcionario(id_concessionaria, nome, telefone, cargo, salario, escolaridade)
        elif opcao == "6":
            print("Saindo do painel administrativo...")
            break
        else:
            print("Opção inválida!")