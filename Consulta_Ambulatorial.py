"""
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
"""

# Pequenas mudanças feitas. Como  as variaveis globais vão ficar na main , foi feito a troca para os parametos da função.
# Cada cadastro de consulta vai ser um dicionario(Info. do paciente com as palavras chave),todos eles vão estar dentro de uma lista pra facilitar a soma de consultas.
# Colocado um while pra englobar toda a função. Dessa forma o usuario pode dadastrar quantas consultas quiser de uma vez só. 

import os # importação para a limpeza da tela sempre que entrar nesse menu.

def consulta(consultas, marcador_consulta, faturamento_consulta):
    while True:
        os.system("cls" if os.name == "nt" else "clear")#Limpa a tela antes de exibir o titulo. Pra ficar mais organizado o output
        print("\n=== CONSULTAS ===")

        #Tratamento dos dados do paciente com try except .(Nome|telefone|data)
        while True:
            try:
                nome_consulta = input("Digite o nome do paciente: ").strip()
                if nome_consulta == "" or nome_consulta.isdigit():#Verifica se toda a entreda é numero
                    raise ValueError("Nome inválido! Não pode ficar vazio nem conter apenas números.")

                telefone = input("Digite o telefone de contato com ddd (apenas números): ").strip()
                if not telefone.isdigit() or len(telefone) < 11:
                    raise ValueError("Telefone inválido! Digite apenas números (mínimo 11 dígitos).")

                data = input("Digite a data da consulta (apenas números, ex: 11122026): ").strip()
                if len(data) != 8 or not data.isdigit(): #Verifica se toda a entreda é numero 
                    raise ValueError("Data inválida! Digite exatamente 8 números (ex: 11122026).")

                break  # Sai do laço se todos os 3 campos estiverem corretos

            except ValueError as erro:
                print(f"\nErro: {erro} Tente novamente.\n")

        while True:
            # Validação com try/except caso a pessoa digite errado
            try:
                especialidade = int(input("Escolha a especialidade:\n1 - Pediatria\n2 - Cardiologia\n3 - Neurologia\nOpção: "))
            except ValueError:
                print("Entrada inválida! Digite 1, 2 ou 3.")
                continue
            # Pequena reorganizaçao , pra melhor visualizaçao das informações.
            # Unificando o print das expecialidades no final. o Case mostra cada uma e atribui valor.    
            match especialidade:
                case 1:
                    nome_esp = "Pediatria"
                    valor = 150.00
                case 2:
                    nome_esp = "Cardiologia"
                    valor = 120.00
                case 3:
                    nome_esp = "Neurologia"
                    valor = 120.00
                case _:
                    print("Opção inválida, tente novamente!")
                    continue

            print(f"\nConsulta de {nome_esp} - valor: R$ {valor:.2f}\nDeseja confirmar? 'S' para sim, 'N' para não:")
            confirma_consulta = input("Confirmação: ").strip().upper()
            # Pequena alteraçao na confirmação de consulta.
            # Para melhor visualização
            # E a crianção do dicionário  com as informações do paciente. 
            if confirma_consulta == "S":
                consultas.append({
                    "nome": nome_consulta,
                    "telefone": telefone,
                    "data": data,
                    "especialidade": nome_esp,
                    "valor": valor
                })
                marcador_consulta += 1
                faturamento_consulta += valor
                print("Consulta agendada!")
                break
            elif confirma_consulta == "N":
                print("Consulta cancelada!")
                break
            else:
                print("Dígito errado, tente novamente!")

        # While para cadastrar quantas consultas quiser antes de voltar pra main
        while True:
            continuar = input("\nDeseja cadastrar outra consulta? ('S' para sim, 'N' para voltar ao menu): ").strip().upper()
            if continuar == "S":
                break
                
            elif continuar == "N":
                return marcador_consulta, faturamento_consulta
            else:
                print("Opção inválida! Digite 'S' ou 'N'.")

"""
#Teste
consultas_teste = []
qtd_teste = 0
faturamento_teste = 0.0

# Chama a função passando os valores iniciais e guarda o retorno
qtd_teste, faturamento_teste = consulta(consultas_teste, qtd_teste, faturamento_teste)

# Validaçao se salvou
print("\n--- RESULTADO DO TESTE ---")
print("Lista de consultas:", consultas_teste)
print("Total de consultas:", qtd_teste)
print("Faturamento acumulado: R$", faturamento_teste)

"""