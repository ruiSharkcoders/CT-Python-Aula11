"""Desenvolva um programa que calcule e apresente a área de um círculo. O programa deve:

Importar a constante pi (pi) do módulo math.

Solicitar ao utilizador o raio do círculo.

Calcular a área utilizando a fórmula: Área = pi * raio^2.

Exibir o resultado final arredondado para duas casas decimais.

Resposta Esperada (Exemplo com entrada: Raio = 5):
Por favor, insira o raio do círculo: 5 A área do círculo com raio 5.0 é 78.54"""

















from math import pi

raio = float(input("Por favor, insira o raio do círculo: "))

area = pi * (raio ** 2)

print(f"A área do círculo com raio {raio} é {area:.2f}")