import re

NUM_OR_DOT_REGEX = re.compile(r'[0-9.]$')

def isNumOrDot(string: str):
    return bool(NUM_OR_DOT_REGEX.search(string))

def isValidNumber(string: str):
    try:
        float(string)
        return True
    except ValueError:
        return False

def isEmpty(string: str):
    return len(string) == 0
def parseNumber(string: str):
    try:
        number = float(string)
        # Se o número for inteiro (sem parte decimal significativa), retorna int
        if number.is_integer():
            return int(number)
        return number
    except ValueError:

        raise ValueError(f"Valor inválido: {string}")
    




