import hashlib 

def calcular_posicoes(identificador, k, m):
    # SHA-256 sempre gera o mesmo resultado pro mesmo texto
    resumo = hashlib.sha256(identificador.encode("utf-8")).digest() 

    h1 = int.from_bytes(resumo[0:8], "big")
    h2 = int.from_bytes(resumo[8:16], "big")

    if m == 1:
        return [0] * k   # se m foi 1 só existe a posição 0

    # o passo fica entre 1 e m-1, se fosse 0, as k posições seriam todas iguais
    passo = h2 % (m - 1) + 1

    posicoes = []
    for i in range(k):
        posicoes.append((h1 + i * passo) % m)
    return posicoes
