from services.user_services import insert_user, buscar_usuario, login_cliente, recuperar_senha
from services.funcionarios_services import buscar_funcionario
from view.admin_view import panel
from view.client_view import client_panel

while True:
    print("1 - Portal do Cliente\n2 - Portal do Funcionário\n3 - Sair")
    portal = input("Escolha o portal: ")
    if portal == "1":
        while True:
            print("\nPortal do Cliente: ")
            print("1 - Criar Conta\n2 - Fazer Login\n3 - Recuperar Senha\n4 - Buscar Usuário\n5 - Voltar")
            opcao = input("Digite a opção: ")
            if opcao == "1":
                nome = input("Nome: ")
                telefone = input("Telefone: ")
                email = input("E-mail: ")
                senha = input("Senha: ")
                cpf = input("CPF: ")
                insert_user(nome, telefone, email, senha, cpf)
            elif opcao == "2":
                print("\nLogin de Cliente:")
                cpf = input("Digite seu CPF: ")
                senha = input("Digite sua Senha: ")
                cliente = login_cliente(cpf, senha)
                if cliente:
                    client_panel(cliente[1], cliente[0])
                else:
                    print("CPF ou Senha incorretos.")
            elif opcao == "3":
                print("\nRecuperação de Senha")
                nome_busca = input("Digite seu Nome completo: ")
                cpf_busca = input("Digite seu CPF: ")
                resultado = recuperar_senha(nome_busca, cpf_busca)
                if resultado:
                    print(f"Sua senha atual é: {resultado[0]}")
                else:
                    print("Dados incorretos. Usuário não encontrado.")
            elif opcao == "4":
                nome_busca = input("Digite o Nome: ")
                cpf_busca = input("Digite o CPF: ")
                usuario = buscar_usuario(nome_busca, cpf_busca)
                if usuario:
                    print(f"Nome: {usuario[0]} | Telefone: {usuario[1]} | E-mail: {usuario[2]} | CPF: {usuario[3]}")
                else:
                    print("Usuário não encontrado.")
            elif opcao == "5":
                break
    elif portal == "2":
        print("\nLogin de Funcionário: ")
        id_func = input("Digite o seu ID de Funcionário: ")
        func = buscar_funcionario(id_func)
        if func:
            panel(func[0], id_func)
        else:
            print("Funcionário não encontrado no sistema.")
    elif portal == "3":
        break
    else:
        print("Opção inválida!")