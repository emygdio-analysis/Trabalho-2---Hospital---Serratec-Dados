
"""
def listar_quartos():

    quartos = [0] * 20
    ocupados = 0
    disponiveis = 20

 
"""

#A funçao anterior só criava uma lista com 20 zeros que não fica compativel com outros dados.
import os


def listar_quartos(quartos):
    os.system("cls" if os.name == "nt" else "clear")# Limpa a tela do menu anterior
    print("=== STATUS DOS QUARTOS ===")

    ocupados = 0
    disponiveis = 0

    for numero, ocupado in quartos.items():
        if ocupado:
            status = "Ocupado"
            ocupados += 1
        else:
            status = "Disponível"
            disponiveis += 1

        print(f"Quarto {numero:02d}: {status}")

    print("-" * 26)
    print(f"Total Disponíveis: {disponiveis} | Total Ocupados: {ocupados}")

"""
#Teste
quartos_teste = {n: False for n in range(1, 21)}

# Marca 3 quartos como ocupados para testar a contagem
quartos_teste[2] = True
quartos_teste[7] = True
quartos_teste[19] = True

# Executa a função
listar_quartos(quartos_teste)

"""