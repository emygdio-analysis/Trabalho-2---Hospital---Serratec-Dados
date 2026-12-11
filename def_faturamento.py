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

