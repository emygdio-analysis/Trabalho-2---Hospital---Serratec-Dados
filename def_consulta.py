def consulta():
    global marcador_consulta, faturamento_consulta
    print("===CONSULTAS===")
    nome_consulta = input("Digite o nome do paciente: ")
    if nome_consulta == "":
        print("Erro! Precisa preencher o nome")
        consulta()
    else:
        telefone = input("Digite o telefone de contato: ")
    
    while True:
        especialidade = int(input("Escolha a especialidade:\n1 - Pediatria\n2 - Cardiologia\n3 - Neurologia\nOpção:"))
        match especialidade:
            case 1:
                print("Consulta de Pediatria - valor: R$150\nDeseja confirmar? 'S' para sim, 'N' para não:")
                confirma_consulta = input("Confirmação: ").upper()
                if confirma_consulta == "S":
                    print("Consulta agendada!")
                    marcador_consulta += 1
                    faturamento_consulta += 150
                    # main()
                elif confirma_consulta == "N":
                    consulta()
                else:
                    print("Dígito errado, tente novamente!")
            case 2:
                print("Consulta de Cardiologia - valor: R$120\nDeseja confirmar? 'S' para sim, 'N' para não:")
                confirma_consulta = input("Confirmação: ").upper()
                if confirma_consulta == "S":
                    print("Consulta agendada!")
                    marcador_consulta += 1
                    faturamento_consulta += 120
                    # main()
                elif confirma_consulta == "N":
                    consulta()
                else:
                    print("Dígito errado, tente novamente!")
            case 3:
                print("Consulta de Neurologia - valor: R$120\nDeseja confirmar? 'S' para sim, 'N' para não:")
                confirma_consulta = input("Confirmação: ").upper()
                if confirma_consulta == "S":
                    print("Consulta agendada!")
                    marcador_consulta += 1
                    faturamento_consulta += 120
                    # main()
                elif confirma_consulta == "N":
                    consulta()
                else:
                    print("Dígito errado, tente novamente!")
            case _:
                print("Opção inválida, tente novamente!")

consulta()