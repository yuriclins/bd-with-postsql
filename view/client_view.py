from services.user_services import buscar_compras_cliente

def client_panel(nome_cliente, id_cliente):
    while True:
        print(f"\nSeja Bem-vindo! {nome_cliente}\nDeseja listar seus veículos comprados?\n1 - Para sim\n2 - Para Sair")
        opcao = input("Digite a opção: ")
        
        if opcao == "1":
            print("\nLista de Veículos comprados pelo CPF: ")
            compras = buscar_compras_cliente(id_cliente)
            if compras:
                for compra in compras:
                    print(f"ID Venda: {compra[0]} | Veículo: {compra[1]} | Modelo: {compra[2]} | Cor: {compra[3]} | Valor: {compra[4]} | Data: {compra[5]}")
            else:
                print("Você ainda não possui veículos comprados.")
        elif opcao == "2":
            print("Retornando ao Menu anterior.")
            break
        else:
            print("Opção inválida!")