# Função para ler um número inteiro com validação
def ler_inteiro(mensagem):
    """
    Lê um número inteiro do usuário com validação.
    Se o usuário digitar algo inválido, solicita novamente.
    """
    while True:
        try:
            numero = int(input(mensagem))  # Tenta converter a entrada para inteiro
            return numero  # Retorna o valor se for válido
        except ValueError:
            print("Erro: Você não digitou um número inteiro válido. Tente novamente.")

# Função para ler um número real (float) com validação
def ler_float(mensagem):
    """
    Lê um número real (float) do usuário com validação.
    Se o usuário digitar algo inválido, solicita novamente.
    """
    while True:
        try:
            numero = float(input(mensagem))  # Tenta converter a entrada para float
            return numero  # Retorna o valor se for válido
        except ValueError:
            print("Erro: Você não digitou um número válido. Tente novamente.")

# Solicita o nome do usuário
entrada = input("Digite seu nome: ")
if isinstance(entrada, str) and entrada.strip() != "":
    # Verifica se o nome não está vazio ou só com espaços
    print(f"Olá, {entrada}!")  # Saudação personalizada
else:
    print("Entrada inválida para nome.")  # Mensagem de erro caso nome seja inválido

# Solicita um número inteiro como exemplo
numero = ler_inteiro("Digite um número inteiro: ")
print(f"O número digitado é {numero}.")  # Exibe o número digitado

# Solicita os dados necessários para o cálculo do IMC
peso = ler_float("Qual seu peso em kilogramas? ")        # Ex: 70.5
altura = ler_float("Qual sua altura em metros? ")        # Ex: 1.75
idade = ler_inteiro("Qual sua idade? ")                  # Ex: 25

# Cálculo do IMC
alt = altura * altura          # Altura ao quadrado
imc = peso / alt               # Fórmula do IMC: peso / (altura * altura)

# Classificação do IMC de acordo com a OMS
if imc <= 18.4: 
    print("Seu IMC é de:", imc, "Você está abaixo do peso normal!")

elif imc <= 24.9:
    print("Seu IMC é de:", imc, "Você está no peso normal!")

elif imc <= 29.9:
    print("Seu IMC é de:", imc, "Você está com excesso de peso!")

elif imc <= 34.9:
    print("Seu IMC é de:", imc, "Você está com obesidade nível I!")

elif imc <= 39.9: 
    print("Seu IMC é de:", imc, "Você está com obesidade nível II!")

else:
    print("Seu IMC é de:", imc, "Você está com obesidade nível III!")
