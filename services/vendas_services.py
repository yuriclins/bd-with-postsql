from config.db import criar_conexao

def efetuar_venda(id_funcionario, id_cliente, chassi):
    conn = criar_conexao()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO vendas (id_funcionario, id_cliente, chassi) VALUES (%s, %s, %s)", (id_funcionario, id_cliente, chassi))
    cursor.execute("UPDATE produtos SET status = 'Vendido' WHERE chassi = %s", (chassi,))
    conn.commit()
    cursor.close()
    conn.close()
    print("Venda efetuada com sucesso!")

def buscar_venda(id_venda):
    conn = criar_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT id_venda, id_funcionario, id_cliente, chassi, data_venda FROM vendas WHERE id_venda = %s", (id_venda,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado