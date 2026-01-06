# Vamos solicitar como entrada dois números e depois, realizar uma operação simples entre eles.
# Por fim, exibiremos o resultado da operação.

# Solicita ao usuário o primeiro número
num1 = float(input("Por favor, insira o primeiro número: "))

# Solicita ao usuário o segundo número
num2 = float(input("Por favor, insira o segundo número: "))

# Solicita ao usuário a operação desejada
operacao = input("Por favor, escolha a operação (+, -, *, /): ")

# Realiza a operação escolhida
if operacao == "+":
    resultado = num1 + num2
    print("O resultado da soma é:", resultado)
elif operacao == "-":
    resultado = abs(num1 - num2)
    print("O resultado da subtração é:", resultado)
elif operacao == "*":
    resultado = num1 * num2
    print("O resultado da multiplicação é:", resultado)
elif operacao == "/":
    if num2 != 0:
        resultado = num1 / num2
        print("O resultado da divisão é:", resultado)
    else:
        print("Erro: Divisão por zero não é permitida.")
else:
    print("Operação inválida. Por favor, escolha entre +, -, * ou /.")