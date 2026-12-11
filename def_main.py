def main():
    quartos = 
    consultas = 
    pacientes_internados = 

    qtd_consultas = 0
    total_faturado_consultas = 0.0
    qtd_internacoes = 0
    total_faturado_internacoes = 0.0
    valor_internacao = 500.00
    valor_consulta_pedi = 120.00
    valor_consulta_neuro = 120.00
    valor_consulta_cardio = 120.00 

    while True:
        print("\n=======================")
        print("     HOSPITAL XPTO     ")
        print("=========================")
        print("1 - Consulta Ambulatorial")
        print("2 - Internação")
        print("3 - Alta Hospitalar")
        print("4 - Listar Quartos")
        print("5 - Faturamento")
        print("6 - Sair do Programa")
        print("=========================")

        try:
            opcao = int(input("Escolha uma opção: ").strip())

            if opcao < 1 or opcao > 6:
                raise ValueError("Opção fora do intervalo permitido.")

            match opcao :
                case 1:
                    # Def Consulta Ambulatorial
                case 2:
                    # Def Internaçao
                case 3:  
                    # Def Alta Hospitalar  
                case 4:
                    #  Def Listar Quartos
                case 5:
                    # Def Faturamento
                case 6:    
                    print("\nEncerrando o sistema do Hospital XPTO. Até logo!")
                    break

        except ValueError:
            print("\nEntrada inválida! Digite apenas um número inteiro entre 1 e 6.")
    

