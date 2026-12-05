import json

CAMPOS_OBRIGATORIOS = [
    "arquivo_historico",
    "arquivo_consultas",
    "arquivo_banco",
    "arquivo_saida",
    "arquivo_relatorio",
    "quantidade_esperada",
    "taxa_falsos_positivos",
]


def carregar_configuracao(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        config = json.load(arquivo)
    validar_configuracao(config)
    return config


def validar_configuracao(config):
    for campo in CAMPOS_OBRIGATORIOS:
        if campo not in config:
            raise ValueError(f"Campo ausente no config.json: {campo}")

    n = config["quantidade_esperada"]
    if not isinstance(n, int) or n <= 0:
        raise ValueError("quantidade_esperada deve ser um número inteiro maior que 0")

    p = config["taxa_falsos_positivos"]
    if not isinstance(p, (int, float)) or not (0 < p < 1):
        raise ValueError("taxa_falsos_positivos deve estar entre 0 e 1 (sem incluir 0 e 1)")
