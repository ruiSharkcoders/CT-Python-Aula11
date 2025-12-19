"""Desenvolva um jogo em que o utilizador deve adivinhar um número aleatório escolhido pelo computador entre 1 e 100. 
O programa deve:

Gerar um número secreto usando randint (módulo random).

Solicitar palpites ao utilizador num ciclo contínuo.

Após cada palpite errado, dar uma dica, indicando se o número secreto é maior ou menor que o palpite.

Contar o número de erros (jogadas) e exibi-lo quando o utilizador acertar.

Resposta Esperada (Exemplo com número secreto 42):

Escolha um número entre 1 e 100

Digite seu palpite: 50 Errado! O número é menor 
Digite seu palpite: 25 Errado! O número é maior 
Digite seu palpite: 42 Foram necessárias 3 jogadas"""



var = randint(1, 100)














from random import randint

python = randint(1,100)
erros = 0

print('Escolha um número entre 1 e 100')
print()

while True:
    erros +=1
    perg = int(input('Digite seu palpite: '))
    if python > perg:
        print('Errado! O número é maior')
    elif python < perg:
        print('Errado! O número é menor')
    else:
        break

print('Foram necessárias',erros,'jogadas')