import os
"""
marcador_consulta = 0
faturamento_consulta = 0
qtd_internacoes = 0
   

def faturamento():
    total_faturado_internacoes = qtd_internacoes * 500
    faturamento_geral = total_faturado_internacoes + faturamento_consulta
    print(f"Total de consultas: {marcador_consulta}")
    print(f"Faturamento - consultas: R${faturamento_consulta}")
    print(f"Total de internações: {qtd_internacoes}")
    print(f"Faturamento - internações: R${total_faturado_internacoes}")
    print(f"Faturamento total: {faturamento_geral}")

"""

# Tirado as variaveis pra poder ser importado pra main só a função
# Formatação mais padronizada como as outras .  
def faturamento(marcador_consulta, faturamento_consulta, qtd_internacoes):
    os.system("cls" if os.name == "nt" else "clear") # Colocada pra limpar o menu anterior e só aparecer o faturamento na saida

    total_faturado_internacoes = qtd_internacoes * 500
    faturamento_geral = total_faturado_internacoes + faturamento_consulta

    print("=== RELATÓRIO DE FATURAMENTO ===")
    print(f"Total de consultas: {marcador_consulta}")
    print(f"Faturamento - consultas: R$ {faturamento_consulta:.2f}")
    print(f"Total de internações: {qtd_internacoes}")
    print(f"Faturamento - internações: R$ {total_faturado_internacoes:.2f}")
    print(f"Faturamento total: R$ {faturamento_geral:.2f}")

    #Usado para o programa estepar uma ação do usuario para voltar a tela do menu.
    #Caso tire esse input ele roda tudo e automaticamente volta para o menu anterior.
    input("\nPressione ENTER para voltar ao menu...")
