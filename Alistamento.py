"""Crie um programa para verificar a situação de um jovem em relação ao 
alistamento militar obrigatório. O programa deve:

Obter o ano atual a partir do módulo datetime.

Solicitar o ano de nascimento do jovem.

Calcular a idade.

Informar ao utilizador se:

Ainda não está no prazo (e quantos anos faltam para os 18).

Já está no prazo, indicando quantos anos está atrasado.

Resposta Esperada (Exemplo com ano atual 2025):

Cenário 1 (Nascido em 2010 - 15 anos): Qual o ano de nascimento do jovem? 2010

Ainda não esta no prazo de alistamento militar. Ainda lhe falta 3 anos.

Cenário 2 (Nascido em 2005 - 20 anos): Qual o ano de nascimento do jovem? 2005

Já esta no prazo de alistamento militar. Estas atrasado em 2 anos."""






from datetime import date

hoje=date.today().year
nasc=int(input('Qual o ano de nascimento do jovem? '))
idade=hoje-nasc
prazo = 18-idade
print()
if idade<=17:
    print('Ainda não esta no prazo de alistamento militar. Ainda lhe falta', prazo,'anos.')
else:
    print('Já esta no prazo de alistamento militar. Estas atrasado em', (-prazo),'anos.')