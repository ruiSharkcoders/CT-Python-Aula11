"""Desenvolva um programa que classifique um atleta na sua categoria desportiva com base na sua idade. O programa deve:

Obter o ano atual a partir do módulo datetime.

Solicitar o ano de nascimento do atleta e calcular a idade.

Classificar o atleta nas seguintes bases:

Até 9 anos: Mirim

Até 14 anos: Infantil

Até 19 anos: Júnior

Até 25 anos: Sénior

Acima de 25 anos: Master

Resposta Esperada (Exemplo com idade 16):

Qual o ano de nascimento do atleta? 2009

Este atleta é da base Junior"""






from datetime import date

hoje=date.today().year
nasc=int(input('Qual o ano de nascimento do atleta? '))
idade=hoje-nasc
print()
if idade<=9:
    print('Este atleta é da base Mirin')
elif idade<=14:
    print('Este atleta é da base Infantil')
elif idade<=19:
    print('Este atleta é da base Junior')
elif idade<=25:
    print('Este atleta é da base Senior')
else:
    print('Este atleta é da base Master')