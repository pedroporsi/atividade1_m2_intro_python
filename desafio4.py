from utils import solicitar_float_em_intervalo

'''
Leia a nota final de três provas (0 a 10). Calcule a média e informe:
a. Média ≥ 7: aprovado
b. Média ≥ 5 e <7: recuperação
c. Média <5: reprovado
d. Se alguma nota for 0: reprovado automático
'''

def calcular_notas():
    print("Calculadora de notas:\n")

    nota1 = solicitar_float_em_intervalo('Digite a primeira nota (0 a 10): ', 0, 10)
    nota2 = solicitar_float_em_intervalo('Digite a segunda nota (0 a 10): ', 0, 10)
    nota3 = solicitar_float_em_intervalo('Digite a terceira nota (0 a 10): ', 0, 10)
    media = (nota1 + nota2 + nota3) / 3
    
    if media >= 7:
        print(f"Parabens voce foi aprovado com {media:.2f} pontos!")
    elif media >= 5 and media < 7:
        print(f"Voce esta em recuperação com {media:.2f} pontos") 
    else:
        print(f"Voce foi reprovado com {media:.2f}. Estude mais!")
    return media

calcular_notas()