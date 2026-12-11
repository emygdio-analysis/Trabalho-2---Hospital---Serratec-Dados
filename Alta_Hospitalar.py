"""
def alta_hospitalar():

    if opcao == 3:

        numero = input(print("Coloque o numero do quarto que receberá alta: "))

        for i range(listar_quartos):

            if numero == [i]["quarto"]:

            print("Deseja confirmar a liberação?")

            confirmacao = input("Digite S para confirmar: ")

                if confirmacao.upper() == "S":

                    listar_quartos[i]["ocupado"] = False

                    print("Alta realizada com sucesso!")

                    quartos(lista_quartos[i]["quarto"])

                    contabilizar_quartos()

                else:

                    print("Alta cancelada!")

                return
    
        print("Paciente não encontrado.") 
"""

import os
from Listar_Quartos import listar_quartos # Aparecer a lista de quartos aqui também.

#Pequenas mudanças feitas.

def alta_hospitalar(quartos, pacientes_internados):
    while True:
        os.system("cls" if os.name == "nt" else "clear")# Limpar o menu anterior
        listar_quartos(quartos)# Lista atualizada dos quartos
        print("\n=== ALTA HOSPITALAR ===\n")
        
        #Tratamento com try except para validação.
        try:
            numero = int(input("Coloque o número do quarto que receberá alta (1 a 20): "))
        except ValueError:
            print("Entrada inválida! Digite apenas números.")
            input("Pressione ENTER para tentar novamente...")
            continue

        if numero < 1 or numero > 20:
            print("Número inválido! Escolha um quarto entre 1 e 20.")
        elif not quartos[numero]:
            print(f"O quarto {numero} já está disponível!")
        else:
            confirmacao = input("Deseja confirmar a liberação? Digite S para confirmar ou N para cancelar: ").strip().upper()
            if confirmacao == "S":
                quartos[numero] = False
                pacientes_internados.pop(numero, None)
                print(f"Alta realizada com sucesso! O quarto {numero} ficou disponível.")
            else:
                print("Alta cancelada!")

        continuar = input("\nDeseja dar alta para outro quarto? (S/N): ").strip().upper()
        if continuar != "S":
            return