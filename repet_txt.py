# Vamos solicitar uma string e um número inteiro como entrada. Depois teremos que retornar a string repetida o número de vezes informado

# Solicita ao usuário uma string
texto = input("Por favor, insira uma string: ")

# Solicita ao usuário um número inteiro
vezes = int(input("Por favor, insira um número inteiro: "))

# Repete a string o número de vezes informado
texto_repetido = texto * vezes

# Exibe o resultado
print("A string repetida é:", ' '.join([texto] * vezes))

# Saliente-se que todo o código foi gerado pelo github copilot.
# As única instruções fornecida foi a do comentário inicial e solicitação de separar as palavras por espaço.