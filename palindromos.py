# Vamos testar se uma palavra é um palíndromo?!
# Utilize conceitos de manipulação de strings para inverter a palavra e comparar com a original.

def eh_palindromo(palavra):
    # Remove espaços e coloca a palavra em letras minúsculas
    palavra = palavra.replace(" ", "").lower()
    # Verifica se a palavra é igual à sua inversa
    return palavra == palavra[::-1]

# Testando a função
if __name__ == "__main__":
    palavra = input("Digite uma palavra para verificar se é um palíndromo: ")
    if eh_palindromo(palavra):
        print(f'"{palavra}" é um palíndromo!')
    else:
        print(f'"{palavra}" não é um palíndromo.')