"""Crie um programa que sirva como um menu interativo para aceder às funções de manipulação de string definidas
 no módulo Funcoes (pressupondo que existe um ficheiro Funcoes.py com as funções acharletra(), contaletra() e totalstr() que me enviou anteriormente). O programa deve:

Apresentar um menu com as opções: 0: Sair, 1: Achar Letras, 2: Conta Letras, 3: Conta Caracteres.

Executar a função correspondente do módulo Funcoes à escolha do utilizador.

Continuar a apresentar o menu até que o utilizador escolha a opção 0 (Sair).

Resposta Esperada (Exemplo de execução da Opção 2):

=-=-=-=-=-=-=-=-=-=-=-=- MANIPULAÇÃO DE STRING =-=-=-=-=-=-=-=-=-=-=-=-

0: Sair 1: Achar Letras 2: Conta Letras 3: Conta Caracteres Escolha sua opção: 2

Qual a frase? Isto é um exemplo Qual letras deseja procurar? e Esta frase tem 3 letras e

0: Sair 1: Achar Letras 2: Conta Letras 3: Conta Caracteres Escolha sua opção: 0

Obrigado por utilizar o programa"""









import Funcoes #temos de criar ficheiros












print('=-' * 12)
print('MANIPULAÇÃO DE STRING')
print('=-' * 12)

while True:
    print()
    print('0: Sair\n1: Achar Letras\n2: Conta Letras\n3: Conta Caracteres')
    esc = int(input('Escolha sua opção: '))
    if esc == 0:
        print()
        print('Obrigado por utilizar o programa')
        break
    elif esc == 1:
        print()
        Funcoes.acharletra()
    elif esc == 2:
        print()
        Funcoes.contaletra()
    elif esc == 3:
        print()
        Funcoes.totalstr()
    else:
        print('Função Inválida')