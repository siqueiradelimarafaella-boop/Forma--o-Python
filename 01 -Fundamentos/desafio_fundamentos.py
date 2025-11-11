# Descrição - DESAFIO 1
# Neste desafio, você deve escreva uma solução que receba um número inteiro como entrada e determine se ele é par ou ímpar. Dessa forma, a solução deve retornar uma string indicando Par se o número for par e Ímpar se o número for ímpar.

# Documentação Oficial:
# https://docs.python.org/pt-br/3/tutorial/controlflow.html

# Entrada
# A entrada do programa é um único número inteiro.

# Saída
# A saída do programa é uma string que será Par se o número for par e Ímpar se o número for ímpar.

# Exemplos
# A tabela abaixo apresenta exemplos com alguns dados de entrada e suas respectivas saídas esperadas. Certifique-se de testar seu programa com esses exemplos e com outros casos possíveis.


# Solicita ao usuário um número inteiro

# TODO: Verifique se o número é par ou ímpar e imprima o resultado:

numero = int (input())

if numero % 2 == 0:
    print ('Par')
else:
    print('Ímpar')    

# DESAFIO 2 
# Descrição
# Escreva uma solução que informe se um determinado ano é bissexto. Um ano é considerado bissexto se ele for divisível por 4. No entanto, anos que são divisíveis por 100 não são bissextos, a menos que também sejam divisíveis por 400. Esta regra é usada para corrigir o calendário, de modo que ele fique em conformidade com o ano solar.

# REGRA:

# Um ano é bissexto se:
# 1. Ele é divisível por 4 e não é divisível por 100.
# 2. Ou ele é divisível por 400.

# Documentação Oficial:
# https://docs.python.org/pt-br/3/tutorial/controlflow.html

# Entrada
# O programa deve receber um número inteiro que representa o ano a ser verificado.

# Saída
# O programa deve imprimir SIM se o ano for bissexto, ou NÃO se não for bissexto.

# Exemplos
# A tabela abaixo apresenta exemplos com alguns dados de entrada e suas respectivas saídas esperadas. Certifique-se de testar seu programa com esses exemplos e com outros casos possíveis.

def verificador_ano_bissexto():
    ano = int(input())

    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        print('SIM')
    else:
        print('NÃO') 

verificador_ano_bissexto()           


# DESAFIO 3 
# Descrição
# Neste desafio, implemente uma solução para completar a função conta_vogais que conta o número de vogais em uma string fornecida como entrada. Vogais são caracteres específicos sem acentuação, incluindo tanto letras minúsculas quanto maiúsculas (aeiouAEIOU).

# Para resolver este desafio, siga os passos abaixo:

# 1. Defina um conjunto de vogais: Primeiramente, crie um conjunto contendo todas as vogais sem acentuação, incluindo tanto letras minúsculas quanto maiúsculas.

# 2. Inicialize um contador: Em seguida, crie uma variável para contar o número de vogais encontradas na string, começando com zero.

# 3. Itere pelos caracteres da string: Aqui percorremos cada caractere na string de entrada para verificar se é uma vogal.

# 4. Verifique se o caractere é uma vogal: Para cada caractere, verifique se ele está presente no conjunto de vogais definido no passo 1. Se o caractere for uma vogal, incremente o contador em 1.

# 5. Retorne o contador: Após percorrer todos os caracteres da string, retorne o valor do contador, que representa o número total de vogais na string.

# Documentação Oficial:
# https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements

# Entrada
# A função recebe como entrada uma única string contendo letras/palavras.

# Saída
# A função deve retornar um número inteiro que representa o total de vogais encontradas na string de entrada.
 

# Exemplos
# A tabela abaixo apresenta exemplos com alguns dados de entrada e suas respectivas saídas esperadas. Certifique-se de testar seu programa com esses exemplos e com outros casos possíveis.

def conta_vogais(texto):
    # TODO: Defina um conjunto de vogais tanto minúsculas quanto maiúsculas:
    vogais = set('AEIOUaeiou')
    
    contador = 0
    
    # Iteramos pelos caracteres da string
    for char in texto:
        
        if char in vogais:
            contador += 1 
    
    return contador

# Solicitamos ao usuário que insira uma string
texto = input()

# Chamamos a função conta_vogais e exibimos o resultado
resultado = conta_vogais(texto)
print(f"O número de vogais na string '{texto}' é: {resultado}")
