print("")
print("CALCULADORA v1")
print("")
print("digite a operação desejada")
print("")

print("1  Soma")
print("2  Subtração")
print("3  Multiplicação")
print("4  Divisão")
print("5  Potenciação")
print("6  Radiciação")

op = int(input("Escolha a operação: "))

if op == 6:
    a = float(input("Digite o número: "))
elif op > 6:
	print("")
	print("digite uma opçao valida")
else:
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))

if op == 1:
    print("Resultado:", a + b)

elif op == 2:
    print("Resultado:", a - b)

elif op == 3:
    print("Resultado:", a * b)

elif op == 4:
    if b != 0:
        print("Resultado:", a / b)
    else:
        print("Erro: divisão por zero")

elif op == 5:
    print("Resultado:", a ** b)

elif op == 6:
    print("Resultado:", a ** 0.5)
else:
    print("Opção inválida")
