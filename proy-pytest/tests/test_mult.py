
import pytest


def multi(x, y):
    """Funcion de multiplicacion de dos numeros"""

    return x * y

def multi_test():

    assert multi(2, 5) == 10
    assert multi(4, 4) == 16
