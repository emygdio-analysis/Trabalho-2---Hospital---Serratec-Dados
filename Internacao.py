
""""
quartos = {}
#função para criar os quartos
def listar_quartos():
    ocupados = 0
    disponiveis = 20
    for n in range(1, 21):
     quartos[n] = False

#quantidade de internações
qtd_internacoes = 0
#obs: Colocar o try exception (raise)
#função para realizar a internação
def internacao():
    paciente_internacao = {
    "nome":"",
    "telefone":"",
    "data":"",
    }

    #fazer o cadastro do paciente_internacao
    #verificar se o nome não esta vazio
    nome = ""
    while nome.strip() == "":
        nome = input("Nome do paciente: ")
        if nome.strip() == "":
            print("Nome inválido! Digite novamente.")
    
    telefone = input("Digite o telefone: ")
    data = input("Data:  ex.: dd/mm/aaaa")
        
    paciente_internacao["nome"] = nome
    paciente_internacao["telefone"] = telefone
    paciente_internacao["data"] = data
    
    
    #verificar se o quarto está disponível e caso esteja colocar para cadastrar 
    while True:
        listar_quartos() #printar os quartos disponiveis
        
        try:
            escolha = int(input("Digite o número do quarto que deseja: "))
            if escolha < 1 or escolha > 20:
                raise ValueError
        except ValueError:
            print("Valor inválido! Digite um número de 1 a 20.")
            continue
        
        #se o quarto que ele digitou
        if quartos[escolha] == False:
            quartos[escolha] = True
            print (f"Quarto reservado com sucesso!")
            qtd_internacao +=1;
            return qtd_internacoes
        elif  quartos[escolha] == True:
            print("Quarto Ocupado!")
            return True
        else :
            print("Valor inválido")
            return True
listar_quartos()

"""

import os
from Listar_Quartos import listar_quartos

#Função de criar os quartos estava sendo feita aqui , mas foi passada pra main , por ser uma função auxiliar e pequena .
def internacao(quartos, pacientes_internados, qtd_internacoes):
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=== INTERNAÇÃO ===")

        # Tratamento dos dados do paciente com try except.(Nome|telefone|data) obs: Foi reutilizado o mesmo padrão feito em consulta.
        while True:
            try:
                nome_internacao = input("Digite o nome do paciente: ").strip()
                if nome_internacao == "" or nome_internacao.isdigit():  # Verifica se toda a entrada é número
                    raise ValueError("Nome inválido! Não pode ficar vazio nem conter apenas números.")

                telefone = input("Digite o telefone de contato com ddd (apenas números): ").strip()
                if not telefone.isdigit() or len(telefone) < 11:
                    raise ValueError("Telefone inválido! Digite apenas números (mínimo 11 dígitos).")

                data = input("Digite a data da internação (apenas números, ex: 11122026): ").strip()
                if len(data) != 8 or not data.isdigit():  # Verifica se toda a entrada é número
                    raise ValueError("Data inválida! Digite exatamente 8 números (ex: 11122026).")

                break  # Sai do laço se todos os 3 campos estiverem corretos

            except ValueError as erro:
                print(f"\nErro: {erro} Tente novamente.\n")

        paciente_internacao = {
            "nome": nome_internacao,
            "telefone": telefone,
            "data": data,
        }

        # Verificar se o quarto está disponível e reservar
        while True:
            listar_quartos(quartos)

            try:
                escolha = int(input("\nDigite o número do quarto que deseja (1 a 20): "))
                if escolha < 1 or escolha > 20:
                    raise ValueError
            except ValueError:
                print("Valor inválido! Digite um número de 1 a 20.")
                input("Pressione ENTER para tentar novamente...")
                continue

            if quartos[escolha] == False:
                quartos[escolha] = True
                pacientes_internados[escolha] = paciente_internacao
                print("Quarto reservado com sucesso!")
                qtd_internacoes += 1
                break
            elif quartos[escolha] == True:
                print("Quarto Ocupado!")
                input("Pressione ENTER para escolher outro quarto...")
                continue
            else:
                print("Valor inválido")
                input("Pressione ENTER para tentar novamente...")
                continue

        # While na funçao toda pra poder internar mais de um paciente.
        continuar = input("\nDeseja internar outro paciente? (S/N): ").strip().upper()
        if continuar != "S":
            return qtd_internacoes