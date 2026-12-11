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