import random
import sys

from config import carregar_configuracao


# multiplicando por um número ímpar os ids nunca se repetem e ficam embaralhados
def gerar_identificador(i):
    numero = (i * 2654435761) % (2 ** 32)
    return f"USR-{numero:08X}"


def gerar_historico(caminho, quantidade):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        for i in range(quantidade):
            arquivo.write(gerar_identificador(i) + "\n")


# os conhecidos são sorteados entre os ids do histórico
# os desconhecidos vem depois do último id do histórico então nunca entraram nele
def gerar_consultas(caminho, quantidade, quantidade_historico, proporcao_conhecidos, semente):
    sorteio = random.Random(semente)
    proximo_desconhecido = quantidade_historico
    with open(caminho, "w", encoding="utf-8") as arquivo:
        for _ in range(quantidade):
            if sorteio.random() < proporcao_conhecidos:
                i = sorteio.randrange(quantidade_historico)
            else:
                i = proximo_desconhecido
                proximo_desconhecido += 1
            arquivo.write(gerar_identificador(i) + "\n")


def main():
    if len(sys.argv) > 1:
        caminho_config = sys.argv[1]
    else:
        caminho_config = "config.json"
    config = carregar_configuracao(caminho_config)

    gerar_historico(config["arquivo_historico"], config["quantidade_esperada"])
    gerar_consultas(config["arquivo_consultas"], config["quantidade_consultas"],
                    config["quantidade_esperada"], config["proporcao_conhecidos"],
                    config["semente"])
    print(f"Histórico: {config['quantidade_esperada']} ids em {config['arquivo_historico']}")
    print(f"Consultas: {config['quantidade_consultas']} ids em {config['arquivo_consultas']}")


if __name__ == "__main__":
    main()
