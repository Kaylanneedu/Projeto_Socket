# calc.py - lógica da calculadora 


def calcular(entrada):
    """
    Recebe uma string como "ADD 4 5" e devolve "OK 9"
    ou uma mensagem de erro que começa com "ERROR".
    """
    partes = entrada.strip().split()
    if len(partes) != 3:
        return "ERROR formato esperado: OPERACAO A B"

    op, a, b = partes
    try:
        a = float(a)
        b = float(b)
    except ValueError:
        return "ERROR numero invalido"

    op = op.upper()     # nao importa se maiscula ou minuscula

    if op == "ADD":
        resultado = a + b
    elif op == "SUB":
        resultado = a - b
    elif op == "MUL":
        resultado = a * b
    elif op == "DIV":
        if b == 0:
            return "ERROR divisao por zero"
        resultado = a / b
    else:
        return "ERROR operacao desconhecida"

    return f"OK {resultado:g}"