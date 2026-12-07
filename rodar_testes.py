import json
import os
import subprocess
import sys

PASTA_TESTES = "dados/testes_professor"
PASTA_SAIDA = "dados/saida_testes"


def ler_linhas(caminho):
    with open(caminho, encoding="utf-8-sig") as arquivo:
        return [linha.strip() for linha in arquivo if linha.strip()]


def encontrar_casos(pasta):
    casos = []
    for raiz, _, arquivos in os.walk(pasta):
        if "historico.txt" in arquivos and "consultas.txt" in arquivos:
            casos.append(raiz)
    return sorted(casos)


def ler_resultado(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        blocos = arquivo.read().strip().split("\n\n")
    resultado = []
    for bloco in blocos:
        linhas = bloco.split("\n")
        classificacao = linhas[1].split(": ", 1)[1]
        verificacao = linhas[2].split(": ", 1)[1]
        resultado.append((linhas[0].strip(), classificacao, verificacao))
    return resultado


def conferir(historico, consultas, resultado):
    erros = []
    if len(resultado) != len(consultas):
        erros.append(f"{len(consultas)} consultas mas {len(resultado)} respostas")
        return erros
    conhecidos = set(historico)
    for consulta, (identificador, classificacao, verificacao) in zip(consultas, resultado):
        if consulta != identificador:
            erros.append(f"esperava {consulta} e veio {identificador}")
        elif consulta in conhecidos:
            if classificacao != "POSSIVELMENTE_CONHECIDO" or verificacao != "ENCONTRADO":
                erros.append(f"{consulta} está no histórico mas deu {classificacao} / {verificacao}")
        elif (classificacao, verificacao) not in [("DEFINITIVAMENTE_DESCONHECIDO", "DISPENSADA"),
                                                  ("POSSIVELMENTE_CONHECIDO", "NÃO_ENCONTRADO")]:
            erros.append(f"{consulta} não está no histórico mas deu {classificacao} / {verificacao}")
    return erros


def rodar_caso(caso):
    nome = os.path.relpath(caso, PASTA_TESTES).replace(os.sep, "_")
    historico = ler_linhas(os.path.join(caso, "historico.txt"))
    consultas = ler_linhas(os.path.join(caso, "consultas.txt"))

    config = {
        "arquivo_historico": os.path.join(caso, "historico.txt"),
        "arquivo_consultas": os.path.join(caso, "consultas.txt"),
        "arquivo_banco": os.path.join(PASTA_SAIDA, nome + ".db"),
        "arquivo_saida": os.path.join(PASTA_SAIDA, "resultado_" + nome + ".txt"),
        "arquivo_relatorio": os.path.join(PASTA_SAIDA, "relatorio_" + nome + ".txt"),
        "quantidade_esperada": max(1, len(historico)),
        "taxa_falsos_positivos": 0.01,
    }
    caminho_config = os.path.join(PASTA_SAIDA, nome + ".json")
    with open(caminho_config, "w", encoding="utf-8") as arquivo:
        json.dump(config, arquivo, indent=2, ensure_ascii=False)

    execucao = subprocess.run([sys.executable, "estrutura/main.py", caminho_config],
                              capture_output=True, text=True)
    if execucao.returncode != 0:
        return nome, "", ["o programa deu erro:\n" + execucao.stderr.strip()]

    resultado = ler_resultado(config["arquivo_saida"])
    return nome, execucao.stdout, conferir(historico, consultas, resultado)


def main():
    global PASTA_TESTES
    if len(sys.argv) > 1:
        PASTA_TESTES = sys.argv[1]
    os.makedirs(PASTA_SAIDA, exist_ok=True)

    casos = encontrar_casos(PASTA_TESTES)
    if not casos:
        print(f"nenhum teste encontrado em {PASTA_TESTES}")
        return

    aprovados = 0
    for caso in casos:
        nome, relatorio, erros = rodar_caso(caso)
        print("=" * 60)
        print(f"teste: {nome}")
        print("=" * 60)
        print(relatorio)
        if erros:
            print(f"FALHOU  {nome}")
            for erro in erros[:5]:
                print("   ", erro)
        else:
            print(f"OK      {nome}")
            aprovados += 1
        print()
    print("=" * 60)
    print(f"{aprovados} de {len(casos)} testes passaram")
    print(f"resultados e relatórios em {PASTA_SAIDA}")


if __name__ == "__main__":
    main()
