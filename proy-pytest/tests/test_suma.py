
import pytest

def suma(a, b):
   """Funcion que suma dos numeros"""
   return a + b

def test_suma():
   assert suma(1, 2) == 3
   assert suma(1, 5) == 6
   assert suma(2, 8) == 10

def test_suma_fails():
   assert suma(1, 6) == 9
   assert suma(5, 2) == 9
