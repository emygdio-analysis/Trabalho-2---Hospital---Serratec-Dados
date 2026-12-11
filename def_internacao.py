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