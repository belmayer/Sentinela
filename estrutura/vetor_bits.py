
class VetorBits:

    def __init__(self, m):
        if m <= 0:
            raise ValueError("O tamanho do vetor deve ser maior que zero.")
        self.m = m

        # arredonda pra cima
        quantidade_bytes = (m + 7) // 8

        self.bytes = bytearray(quantidade_bytes)



    def marcar(self, i):
        if i < 0 or i >= self.m:
            raise IndexError("Posição fora do vetor.")

# acha em qual byte a posição está e em qual indice interno
        indice_byte = i // 8
        posicao_bit = i % 8

        mascara = 1 << posicao_bit

        self.bytes[indice_byte] |= mascara



    def consultar(self, i):
        if i < 0 or i >= self.m:
            raise IndexError("Posição fora do vetor.")

        indice_byte = i // 8
        posicao_bit = i % 8

        mascara = 1 << posicao_bit

        return (self.bytes[indice_byte] & mascara) != 0


#conta quantos bytes estao sendo utilizados 
    def memoria_bytes(self):
        return len(self.bytes)
