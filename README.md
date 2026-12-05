# Operação Sentinela - Bloom Filter com SQLite

Classificação preliminar de identificadores com um Bloom Filter implementado do zero, feito sem bibliotecas prontas
e verificação definitiva em SQLite com tabela indexada.

## Requisitos
Python 3 (só bibliotecas padrão, não precisa instalar nada).

## Como rodar (sempre a partir da pasta raiz)
1. Gerar os dados (2 milhões de ids no histórico e 500 mil consultas):
   ```
   python estrutura/gerar_dados.py
   ```
2. Rodar com a configuração padrão (`config.json`):
   ```
   python estrutura/main.py
   ```
3. Rodar os experimentos:
   ```
   python estrutura/main.py experimento_A.json   # p = 5%
   python estrutura/main.py experimento_B.json   # p = 1%
   python estrutura/main.py experimento_C.json   # p = 0,1%
   ```
Os resultados e relatórios são gravados em `dados/`. Os relatórios dos experimentos
já executados estão em `resultados/`.

## Parâmetros
Todos ficam no `config.json` (n, p, caminhos dos arquivos, quantidade de consultas e semente).
Não é preciso mudar o código.

## Arquivos
- `config.py`: lê e valida o config.json
- `hash.py`: SHA-256 + duplo hash para calcular as k posições
- `vetor_bits.py`: vetor de bits com bytearray
- `bloom_filter.py`: cálculo de m e k, adicionar e consultar
- `banco_dados.py`: tabela SQLite com PRIMARY KEY (indexada)
- `processamento.py`: leitura linha a linha, construção, classificação e verificação
- `metricas.py`: taxa observada e relatório de execução
- `main.py`: programa principal
- `gerar_dados.py`: gera os arquivos de teste