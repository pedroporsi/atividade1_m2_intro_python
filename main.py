from utils import solicitar_int_em_intervalo

def main():
    while True:
        orientacoes = """Qual código você deseja executar?
              0 - Sair
              1 - Calculadora de bônus no salário
              2 - Classificação de triângulos
              3 - Calculadora de IMC
              4 - Calculadora de notas
              5 - Validação de datas
              6 - Verificação de eligibilidade para voto
              7 - Classificação de risco em dívias
              8 - Jogo de advinhação de cartas
              9 - Calculadora de desconto em produto
              10 - Validação de senha
              """
        
        codigoExecutado = solicitar_int_em_intervalo(orientacoes, 0, 10)

        if codigoExecutado == 0:
            print("Encerrando o programa...")
            break
        elif codigoExecutado == 1:
            from desafio1 import calcular_bonus
        elif codigoExecutado == 2:
            from desafio2 import classificar_triangulos
        elif codigoExecutado == 3:
            from desafio3 import calcular_imc
        elif codigoExecutado == 4:
            from desafio4 import calcular_notas
        elif codigoExecutado == 5:
            from desafio5 import validar_datas
        elif codigoExecutado == 6:
            from desafio6 import pode_votar
        elif codigoExecutado == 7:
            from desafio7 import classificar_risco
        elif codigoExecutado == 8:
            from desafio8 import advinhacao_cartas
        elif codigoExecutado == 9:
            from desafio9 import calcular_desconto
        elif codigoExecutado == 10:
            from desafio10 import validar_senha

main()