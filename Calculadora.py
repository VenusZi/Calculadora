#def = definir uma possivel variavel

def Soma(): #não existe na visão do código
    x = float(input("Digite o primeiro número: "))
    y = float(input("Digite o segundo número: "))
    resultado = x+y
    print(f"O resultado da sua soma é: {resultado}")

def Subtração():
    x = float(input("Digite o primeiro número: "))
    y = float(input("Digite o segundo número: "))
    resultado = x-y
    print(f"O resultado da sua subtração é: {resultado}")

def Multiplicação():
    x = float(input("Digite o primeiro número: "))
    y = float(input("Digite o segundo número: "))
    resultado = x*y
    print(f"O resultado da sua multiplicação é: {resultado}")

def Divisão():
    x = float(input("Digite o primeiro número: "))
    y = float(input("Digite o segundo número: "))
    resultado = x/y
    print(f"O resultado da sua divisão é: {resultado}")

print("Bem-vindo(a) à calculadora em Python!")

