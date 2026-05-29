# Conversor de Números Romanos

class Romano:

    def __init__(self):

        self.valores = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        self.subtracoes_validas = {
            'I': ['V', 'X'],
            'X': ['L', 'C'],
            'C': ['D', 'M']
        }

    # VALIDADOR

    def validar(self, romano):

        if len(romano) == 0:
            return False

        # Verifica caracteres inválidos
        for c in romano:
            if c not in self.valores:
                return False

        repeticoes = 1

        for i in range(len(romano) - 1):

            atual = romano[i]
            prox = romano[i + 1]

            valor_atual = self.valores[atual]
            valor_prox = self.valores[prox]

            # REPETIÇÕES

            if atual == prox:
                repeticoes += 1

                # V, L e D nunca repetem
                if atual in ['V', 'L', 'D']:
                    return False

                # I, X, C e M no máximo 3 vezes
                if repeticoes > 3:
                    return False

            else:
                repeticoes = 1

            # SUBTRAÇÕES

            if valor_atual < valor_prox:

                # Só I, X e C podem subtrair
                if atual not in self.subtracoes_validas:
                    return False

                # Verifica subtração permitida
                if prox not in self.subtracoes_validas[atual]:
                    return False

                # Não pode repetir antes da subtração
                # Ex: IIX é inválido
                if repeticoes > 1:
                    return False

        return True

    # CONVERSOR

    def converter(self, romano):

        total = 0
        i = 0

        while i < len(romano):

            valor_atual = self.valores[romano[i]]

            # Caso subtrativo
            if (
                i + 1 < len(romano)
                and valor_atual < self.valores[romano[i + 1]]
            ):

                total += (
                    self.valores[romano[i + 1]]
                    - valor_atual
                )

                i += 2

            else:
                total += valor_atual
                i += 1

        return total

# PROGRAMA PRINCIPAL

def main():

    romano_obj = Romano()

    print("===================================")
    print(" CONVERSOR DE NÚMEROS ROMANOS ")
    print(" - digite 0 para sair")
    print("===================================\n")

    while True:

        romano = input("Digite um número romano: ").upper()

        if romano == "0":
            print("\nEncerrando programa...")
            break

        if romano_obj.validar(romano):

            resultado = romano_obj.converter(romano)

            print("\nNúmero romano válido!")
            print(f"Valor arábico: {resultado}\n")

        else:
            print("\nNúmero romano inválido!")

# TESTES

# def testes():

#     romano_obj = Romano()

#     entradas = [
#         "I",
#         "IV",
#         "XIX",
#         "XLII",
#         "XCIX",
#         "MMXXIV",
#         "MMMCMXCIX",
#         "IIII",
#         "VX",
#         "IC",
#         "XM",
#         "AB",
#         "VV",
#         "IL",
#         "MCMXC"
#     ]

#     print("\n========== TESTES ==========\n")

#     for numero in entradas:

#         if romano_obj.validar(numero):

#             valor = romano_obj.converter(numero)

#             print(f"{numero} -> válido -> {valor}")

#         else:
#             print(f"{numero} -> inválido")


if __name__ == "__main__":
    #testes()
    main()