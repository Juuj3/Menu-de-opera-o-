# Solicita dois números ao usuário
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Mostra as opções de operação
print("Escolha a operação:")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")

# Solicita a escolha da operação
opcao = input("Digite o número da operação desejada: ")

# Executa apenas a operação escolhida
if opcao == "1":
    resultado = num1 + num2
    print(f"O resultado da soma é: {resultado}")
elif opcao == "2":
    resultado = num1 - num2
    print(f"O resultado da subtração é: {resultado}")
elif opcao == "3":
    resultado = num1 * num2
    print(f"O resultado da multiplicação é: {resultado}")
else:
    print("Opção inválida! Escolha 1, 2 ou 3.")