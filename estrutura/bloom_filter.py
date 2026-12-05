import math

from hash import calcular_posicoes
from vetor_bits import VetorBits


def calcular_m(n, p):
    return math.ceil(-n * math.log(p) / (math.log(2) ** 2))


def calcular_k(m, n):
    return max(1, round((m / n) * math.log(2)))


class BloomFilter:

    def __init__(self, n, p):
        self.n = n
        self.p = p
        self.m = calcular_m(n, p)
        self.k = calcular_k(self.m, n)
        self.vetor = VetorBits(self.m)

    def adicionar(self, identificador):
        for posicao in calcular_posicoes(identificador, self.k, self.m):
            self.vetor.marcar(posicao)

    def talvez_contem(self, identificador):
        # um bit 0 já basta para saber que o id nunca foi adicionado
        for posicao in calcular_posicoes(identificador, self.k, self.m):
            if not self.vetor.consultar(posicao):
                return False
        return True

    def memoria_bytes(self):
        return self.vetor.memoria_bytes()
