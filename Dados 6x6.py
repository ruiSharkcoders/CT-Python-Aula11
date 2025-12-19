"""Crie um programa que simule o lançamento contínuo de dois dados (numerados de 1 a 6) até que ambos os dados caiam no número 6. 
O programa deve:

Utilizar o módulo random para gerar números aleatórios (randint).

Contar e exibir o número de tentativas necessárias.

Mostrar o resultado de cada lançamento de dados.

Resposta Esperada (A resposta real varia devido à aleatoriedade, mas o formato será o seguinte):

Quantas jogadas serão necessárias até aparecer 2 dados de número 6?

Os dois 6s apareceram depois de 156 tentativas!


Bónus:
O utilizador escolhe quais números os dados têm de ser iguais.
Entrada:
Dado 1 : 5
Dado 2 : 3
O dado 1 é 5 e o dado 2 é 3 após X tentativas."""



from random import randint

escolha1 = int(input("Escolha1:")) #5
escolha2 = int(input("Escolha2:")) #3

tentativas = 0
dado1 = randint(1,6)
dado2 = randint(1,6)

while (dado1 != escolha1) or (dado2 !=escolha2): 
    
    tentativas +=1
    dado1 = randint(1,6)
    dado2 = randint(1,6)

    if (dado1 == escolha1) and (dado2 == escolha2):
        break



print(f"Tentativas: {tentativas}, Dado 1: {dado1}, Dado 2: {dado2}")