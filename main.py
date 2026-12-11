"""
Pequeno check list com a organização de cada função:
 1 - Consulta Ambulatorial
 2 - Internação
 3 - Alta Hospitalar
 4 - Listar Quartos
 5 - Faturamento
 6 - Sair do Programa

 Para ficar mais organizado e para melhor visualização foi feito import de todas as funções pra cá, 
 ao invés de fazer um bloco gigante com todo o codigo.

 **Cada arquivo .py tem seu respectivo codigo comentado e as mudanças feitas pelo grupo.


"""
import os
from Alta_Hospitalar import alta_hospitalar
from Consulta_Ambulatorial import consulta
from Faturamento import faturamento
from Internacao import internacao
from Listar_Quartos import listar_quartos

def criar_quartos():
    # Por ser uma função menor ficou aqui na main.
    quartos = {}
    for n in range(1, 21):
        quartos[n] = False
    return quartos

def main():
    quartos = criar_quartos()
    consultas = []
    pacientes_internados = {}

    qtd_consultas = 0
    total_faturado_consultas = 0.0
    qtd_internacoes = 0
  
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=========================")
        print("      HOSPITAL XPTO      ")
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

            match opcao:
                case 1:
                    qtd_consultas, total_faturado_consultas = consulta(consultas, qtd_consultas, total_faturado_consultas)

                case 2:
                    qtd_internacoes = internacao(quartos, pacientes_internados, qtd_internacoes)
                case 3:
                    alta_hospitalar(quartos, pacientes_internados)
                case 4:
                    listar_quartos(quartos)
                    input("\nPressione ENTER para voltar ao menu...")
                case 5:
                    faturamento( qtd_consultas, total_faturado_consultas, qtd_internacoes)
                case 6:
                    print("\nEncerrando o sistema do Hospital XPTO. Até logo!")
                    break

        except ValueError:
            print("\nEntrada inválida! Digite apenas um número inteiro entre 1 e 6.")
            input("Pressione ENTER para tentar novamente...")


if __name__ == "__main__":
    main()