#REGRA
#Calculadora das 4 operações

#Olá

def somar(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        erro = print("Erro, 0 é indivisivel")
        return erro
    else:
        return a / b

usuario = input("Digite seu nome: ").title()
print(f"\nSeja bem-vindo {usuario}!")
while True:
    print("\n---MENU---")
    print("1 - Somar")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")

    opcao = int(input("Digite a opção que você ultilizar: "))
    opcoes ={
        1 : somar,
        2 : subtracao,
        3 : multiplicar,
        4 : divisao,
    }
    if opcao == 5:
        print("Saindo... até logo!")
        break
    if opcao in opcoes:
        nmr1 = float(input("Digite um número: "))
        nmr2 = float(input("Digite outro: "))
        resultado = opcoes[opcao](nmr1, nmr2)
        if resultado.__str__() and not print(None):
            print(resultado)
        else:
            print(f"Resultado : {resultado:.1f}")
    else:
        print("Erro, opção inválida. Tente novamente!")