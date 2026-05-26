import psycopg2

def criar_conexao():
    try:
        return psycopg2.connect(dbname='concessionaria', user='postgres', password='12345678', host='localhost', port='5432')
    except Exception as e:
        print(f"Erro de conexão: {e}")
        return None