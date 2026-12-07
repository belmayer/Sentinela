# Operação Sentinela - Bloom Filter com SQLite

Classificação preliminar de identificadores com um Bloom Filter implementado do zero, feito sem bibliotecas prontas
e verificação definitiva em SQLite com tabela indexada.

## Requisitos
Python 3 (só bibliotecas padrão, não precisa instalar nada).

## Como rodar (sempre a partir da pasta raiz)
1. Gerar os dados (2 milhões de ids no histórico e 500 mil consultas):
   ```
   python3 estrutura/gerar_dados.py
   ```
2. Rodar com a configuração padrão (`config.json`):
   ```
   python3 estrutura/main.py
   ```
3. Rodar os experimentos:
   ```
   python3 estrutura/main.py experimento_A.json   # p = 5%
   python3 estrutura/main.py experimento_B.json   # p = 1%
   python3 estrutura/main.py experimento_C.json   # p = 0,1%
   ```
4. Rodar os testes do professor (a pasta `q1_sentinela` deve estar em `dados/testes_professor/`):
   ```
   python3 rodar_testes.py
   ```
   Ele roda todos os casos de uma vez, mostra o relatório de cada um e confere se as
   respostas estão certas (OK ou FALHOU).

Os resultados e relatórios são gravados em `dados/`. Os relatórios dos experimentos
já executados estão em `resultados/` e os dos testes do professor em `resultados/testes_professor/`.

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
- `rodar_testes.py` (na raiz): roda e confere todos os testes do professor