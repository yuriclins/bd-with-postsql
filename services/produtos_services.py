from config.db import criar_conexao

def cadastrar_produto(chassi, id_concessionaria, nome, modelo, cor, procedencia, ano, valor):
    conn = criar_conexao()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO produtos (chassi, id_concessionaria, nome, modelo, cor, procedencia_importado, ano, valor) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", (chassi, id_concessionaria, nome, modelo, cor, procedencia, ano, valor))
    conn.commit()
    cursor.close()
    conn.close()
    print("Produto cadastrado com sucesso!")

def buscar_produto(chassi):
    conn = criar_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT chassi, id_concessionaria, nome, modelo, cor, procedencia_importado, ano, valor, status FROM produtos WHERE chassi = %s", (chassi,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado