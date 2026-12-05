import sys
import time

from config import carregar_configuracao
from banco_dados import abrir_banco
from processamento import construir_bloom, construir_banco, processar_consultas
from metricas import gerar_relatorio, salvar_relatorio


def main():
    if len(sys.argv) > 1:
        caminho_config = sys.argv[1]
    else:
        caminho_config = "config.json"
    config = carregar_configuracao(caminho_config)

    n = config["quantidade_esperada"]
    p = config["taxa_falsos_positivos"]

    inicio = time.perf_counter()
    bloom, inseridos = construir_bloom(config["arquivo_historico"], n, p)
    tempo_historico = time.perf_counter() - inicio

    conexao = abrir_banco(config["arquivo_banco"])
    construir_banco(conexao, config["arquivo_historico"])

    inicio = time.perf_counter()
    contadores = processar_consultas(bloom, conexao, config["arquivo_consultas"],
                                     config["arquivo_saida"])
    tempo_consultas = time.perf_counter() - inicio
    conexao.close()

    relatorio = gerar_relatorio(config, bloom, inseridos, tempo_historico,
                                tempo_consultas, contadores)
    salvar_relatorio(config["arquivo_relatorio"], relatorio)

    print(relatorio)
    print(f"Resultados gravados em: {config['arquivo_saida']}")
    print(f"Relatório gravado em: {config['arquivo_relatorio']}")

if __name__ == "__main__":
    main()
