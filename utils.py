def solicitar_int_positivo(descricao: str) -> int:
    """Retorna um número inteiro positivo após verificação
    
    Args:
        descricao (str): orientação para o usuáiro a ser impressa

    Returns:
        int: número inserido
    """

    numero = int(input(descricao))
    
    while numero <= 0:
        print("Número deve ser maior que 0")
        numero = int(input(descricao))
    
    return numero

def solicitar_float_positivo(descricao: str) -> float:
    """Retorna um número decimal positivo após verificação
    
    Args:
        descricao (str): orientação para o usuáiro a ser impressa

    Returns:
        float: número inserido
    """

    numero = float(input(descricao))
    
    while numero <= 0:
        print("Número deve ser maior que 0")
        numero = float(input(descricao))
    
    return numero

def solicitar_float_em_intervalo(descricao: str, min: float, max: float) -> float:
    """Retorna um número decimal dentro de um determinado intevalo após verificação
    
    Args:
        descricao (str): orientação para o usuáiro a ser impressa
        min (float): número mínimo que pode ser inserido
        max (float): número máximo que pode ser inserido
        

    Returns:
        float: número inserido
    """

    numero = float(input(descricao))

    while max < numero or numero < min:
        print("Número inserido fora do intervalo!")
        numero = float(input(descricao))
    
    return numero

def solicitar_int_em_intervalo(descricao: str, min: int, max: int) -> int:
    """Retorna um número inteiro dentro de um determinado intevalo após verificação
    
    Args:
        descricao (str): orientação para o usuáiro a ser impressa
        min (int): número mínimo que pode ser inserido
        max (int): número máximo que pode ser inserido
        

    Returns:
        int: número inserido
    """

    numero = int(input(descricao))

    while max < numero or numero < min:
        print("Número inserido fora do intervalo!")
        numero = int(input(descricao))
    
    return numero