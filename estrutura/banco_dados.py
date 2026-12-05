import sqlite3

TAMANHO_LOTE = 10000   # quantos ids são inseridos de uma vez


def abrir_banco(caminho):
    return sqlite3.connect(caminho)


def criar_tabela(conexao):
    # apaga a tabela antiga pra não misturar dados 
    conexao.execute("DROP TABLE IF EXISTS historico")
    conexao.execute("CREATE TABLE historico (identificador TEXT PRIMARY KEY)")
    conexao.commit()


def inserir_identificadores(conexao, identificadores):
    # insere em lotes sem nunca juntar o arquivo inteiro numa lista
    lote = []
    total = 0
    for identificador in identificadores:
        lote.append((identificador,))
        if len(lote) == TAMANHO_LOTE:
            conexao.executemany("INSERT OR IGNORE INTO historico VALUES (?)", lote)
            total += len(lote)
            lote = []
    if lote:   # o que sobrou no último lote
        conexao.executemany("INSERT OR IGNORE INTO historico VALUES (?)", lote)
        total += len(lote)
    conexao.commit() 
    return total 


def existe(conexao, identificador):
    # verificação definitiva
    cursor = conexao.execute(
        "SELECT 1 FROM historico WHERE identificador = ?", (identificador,))
    return cursor.fetchone() is not None
