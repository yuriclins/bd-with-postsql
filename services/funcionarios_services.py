from config.db import criar_conexao

def buscar_funcionario(id_funcionario):
    con = criar_conexao()
    cursor = con.cursor()
    cursor.execute("SELECT nome FROM funcionarios WHERE id_funcionario = %s", (id_funcionario,))
    resultado = cursor.fetchone()
    cursor.close()
    con.close()
    return resultado

def insert_funcionario(id_concessionaria, nome, telefone, cargo, salario, escolaridade):
    con = criar_conexao()
    cursor = con.cursor()
    cursor.execute("INSERT INTO funcionarios (id_concessionaria, nome, telefone, cargo, salario, escolaridade) VALUES (%s, %s, %s, %s, %s, %s)", (id_concessionaria, nome, telefone, cargo, salario, escolaridade))
    con.commit()
    cursor.close()
    con.close()
    print("Funcionario cadastrado com sucesso!")