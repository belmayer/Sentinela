import os


# taxa observada = alarmes falsos / desconhecidos reais (dispensadas + alarmes falsos)
def calcular_taxa_observada(contadores):
    desconhecidos = contadores["dispensadas"] + contadores["alarmes_falsos"]
    if desconhecidos == 0:
        return 0.0
    return contadores["alarmes_falsos"] / desconhecidos


def gerar_relatorio(config, bloom, inseridos, tempo_historico, tempo_consultas, contadores):
    taxa = calcular_taxa_observada(contadores)
    memoria = bloom.memoria_bytes()
    tamanho_historico = os.path.getsize(config["arquivo_historico"])

    linhas = [
        "RELATÓRIO DE EXECUÇÃO",
        "",
        f"Quantidade esperada (n): {config['quantidade_esperada']}",
        f"Taxa de falsos positivos configurada (p): {config['taxa_falsos_positivos']:.3%}",
        f"Tamanho do vetor (m): {bloom.m} bits",
        f"Funções de hash (k): {bloom.k}",
        "",
        f"Memória do Bloom Filter: {memoria} bytes ({memoria / 1024 ** 2:.2f} MB)",
        f"Tamanho do arquivo de histórico: {tamanho_historico} bytes ({tamanho_historico / 1024 ** 2:.2f} MB)",
        f"Ids do histórico inseridos: {inseridos}",
        f"Tempo de carregamento do histórico: {tempo_historico:.2f} s",
        f"Tempo das consultas: {tempo_consultas:.2f} s",
        "",
        f"Consultas processadas: {contadores['consultas']}",
        f"Verificações dispensadas: {contadores['dispensadas']}",
        f"Verificações definitivas: {contadores['verificacoes']}",
        f"Encontrados no banco: {contadores['encontrados']}",
        f"Alarmes falsos: {contadores['alarmes_falsos']}",
        f"Taxa observada de falsos positivos: {taxa:.3%}",
    ]
    return "\n".join(linhas) + "\n"


def salvar_relatorio(caminho, texto):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(texto)
