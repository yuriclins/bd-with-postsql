from config.db import criar_conexao

def insert_user(nome, telefone, email, senha, cpf):
    con = criar_conexao()
    cursor = con.cursor()
    cursor.execute("INSERT INTO clientes(nome, telefone, email, senha, cpf) VALUES (%s, %s, %s, %s, %s) RETURNING id_cliente", (nome, telefone, email, senha, cpf))
    id_cliente = cursor.fetchone()[0]
    con.commit()
    cursor.close()
    con.close()
    print("Usuario cadastrado com sucesso!")
    return id_cliente

def buscar_usuario(nome, cpf):
    con = criar_conexao()
    cursor = con.cursor()
    cursor.execute("SELECT nome, telefone, email, cpf, senha FROM clientes WHERE nome = %s AND cpf = %s", (nome, cpf))
    resultado = cursor.fetchone()
    cursor.close()
    con.close()
    return resultado

def buscar_cliente_por_cpf(cpf):
    con = criar_conexao()
    cursor = con.cursor()
    cursor.execute("SELECT id_cliente, nome FROM clientes WHERE cpf = %s", (cpf,))
    resultado = cursor.fetchone()
    cursor.close()
    con.close()
    return resultado

def login_cliente(cpf, senha):
    con = criar_conexao()
    cursor = con.cursor()
    cursor.execute("SELECT id_cliente, nome FROM clientes WHERE cpf = %s AND senha = %s", (cpf, senha))
    resultado = cursor.fetchone()
    cursor.close()
    con.close()
    return resultado

def buscar_compras_cliente(id_cliente):
    con = criar_conexao()
    cursor = con.cursor()
    cursor.execute("SELECT v.id_venda, p.nome, p.modelo, p.cor, p.valor, v.data_venda FROM vendas v JOIN produtos p ON v.chassi = p.chassi WHERE v.id_cliente = %s", (id_cliente,))
    resultados = cursor.fetchall()
    cursor.close()
    con.close()
    return resultados

def recuperar_senha(nome, cpf):
    con = criar_conexao()
    cursor = con.cursor()
    cursor.execute("SELECT senha FROM clientes WHERE nome = %s AND cpf = %s", (nome, cpf))
    resultado = cursor.fetchone()
    cursor.close()
    con.close()
    return resultado