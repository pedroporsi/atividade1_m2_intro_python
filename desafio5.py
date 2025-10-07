from utils import solicitar_int_em_intervalo

'''
Peça dia, mês e ano. Verifique se a data é válida (meses com 30 ou 31 dias,
fevereiro com 28/29).
'''

def validar_datas():
    print("Validador de datas:\n")

    dia = solicitar_int_em_intervalo('Digite o dia: ', 1, 31)
    mes = solicitar_int_em_intervalo('Digite o mês: ', 1, 12)
    ano = int(input('Digite o ano: '))

    if mes in [4, 6, 9, 11] and dia > 30:
        print('Data inválida')
        return
    if mes == 2:
        if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
            if dia > 29:
                print('Data inválida')
                return
        elif dia > 28:
            print('Data inválida')
            return
    print('Data válida')

validar_datas()