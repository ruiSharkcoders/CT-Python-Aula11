'''Crie um conjunto de três funções Python para manipular strings (cadeias de carateres):

acharletra(): Pede ao utilizador uma palavra e uma letra. Verifica se a letra se encontra na palavra e imprime uma mensagem a confirmar 
ou negar a sua presença.

contaletra(): Pede ao utilizador uma frase e uma letra. Conta o número de vezes que a letra aparece na frase e imprime o total.

totalstr(): Pede ao utilizador uma frase e imprime o número total de carateres (incluindo espaços e pontuação) que a frase contém.

Resposta Esperada (Exemplo de Execução):

Para acharletra(): Digite a palavra? Portugal Qual a letra? g Esta palavra tem a letra g

Para contaletra(): Qual a frase? A casa amarela é bonita Qual letras deseja procurar? a Esta frase tem 6 letras a

Para totalstr(): Digite uma frase? Olá mundo! Esta frase tem 10 caracteres'''























def acharletra():
    nome = input('Digite a palavra? ')
    letra = input('Qual a letra? ')
    if letra in nome:
        print(f'Esta palavra tem a letra {letra}')
    else:
        print(f'Esta palavra não tem a letra {letra}')

def contaletra():
    soma = 0
    nome = input('Qual a frase? ')
    letra = input('Qual letras deseja procurar? ')
    for x in nome:
        if x == letra:
            soma += 1
    print(f'Esta frase tem {soma} letras {letra}')

def totalstr():
    frase = input('Digite uma frase? ')
    print(f'Esta frase tem {len(frase)} caracteres')