from bloom_filter import BloomFilter
from banco_dados import criar_tabela, inserir_identificadores, existe

POSSIVELMENTE_CONHECIDO = "POSSIVELMENTE_CONHECIDO"
DEFINITIVAMENTE_DESCONHECIDO = "DEFINITIVAMENTE_DESCONHECIDO"
ENCONTRADO = "ENCONTRADO"
NAO_ENCONTRADO = "NÃO_ENCONTRADO"
DISPENSADA = "DISPENSADA"


# gerador le uma linha por vez sem carregar o arquivo inteiro
def ler_identificadores(caminho):
    with open(caminho, encoding="utf-8-sig") as arquivo:
        for linha in arquivo:
            identificador = linha.strip()
            if identificador:
                yield identificador


def construir_bloom(caminho_historico, n, p):
    bloom = BloomFilter(n, p)
    inseridos = 0
    for identificador in ler_identificadores(caminho_historico):
        bloom.adicionar(identificador)
        inseridos += 1
    return bloom, inseridos


# leitura separada para o tempo do bloom ser medido sozinho
def construir_banco(conexao, caminho_historico):
    criar_tabela(conexao)
    return inserir_identificadores(conexao, ler_identificadores(caminho_historico))


def classificar(bloom, identificador):
    if bloom.talvez_contem(identificador):
        return POSSIVELMENTE_CONHECIDO
    return DEFINITIVAMENTE_DESCONHECIDO


def verificar(conexao, identificador, classificacao):
    if classificacao == DEFINITIVAMENTE_DESCONHECIDO:
        return DISPENSADA
    if existe(conexao, identificador):
        return ENCONTRADO
    return NAO_ENCONTRADO


def consultar(bloom, conexao, identificador):
    classificacao = classificar(bloom, identificador)
    verificacao = verificar(conexao, identificador, classificacao)
    return classificacao, verificacao


def formatar_resultado(identificador, classificacao, verificacao):
    return (f"{identificador}\n"
            f"Classificação: {classificacao}\n"
            f"Verificação definitiva: {verificacao}\n")


def processar_consultas(bloom, conexao, caminho_consultas, caminho_saida):
    contadores = {
        "consultas": 0,
        "dispensadas": 0,
        "verificacoes": 0,
        "encontrados": 0,
        "alarmes_falsos": 0,
    }
    with open(caminho_saida, "w", encoding="utf-8") as saida:
        for identificador in ler_identificadores(caminho_consultas):
            classificacao, verificacao = consultar(bloom, conexao, identificador)
            saida.write(formatar_resultado(identificador, classificacao, verificacao) + "\n")

            contadores["consultas"] += 1
            if verificacao == DISPENSADA:
                contadores["dispensadas"] += 1
            else:
                contadores["verificacoes"] += 1
                if verificacao == ENCONTRADO:
                    contadores["encontrados"] += 1
                else:
                    contadores["alarmes_falsos"] += 1
    return contadores
