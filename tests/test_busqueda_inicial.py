import pytest
from src.busqueda_lineal import busqueda_lineal, buscar_libro_por_titulo

def test_elemento_existe():
    """prueba basica: elemento existe en la lista"""
    lista = [10, 20, 30, 40, 50]
    resultado = busqueda_lineal(lista, 30)
    assert resultado == 2

def test_elemento_no_existe():
    """Prueba basica: elemento no existe"""
    lista = [10, 20, 30, 40, 50]
    resultado = busqueda_lineal(lista, 99)
    assert resultado == -1

def test_buscar_libro_existe():
    """prueba basica: libro existe en catalogo"""
    catalogo = [
        {'titulo': 'Python Básico', 'autor': 'Juan'},
        {'titulo': 'Java Avanzado', 'autor': 'María'}
    ]
    resultado = buscar_libro_por_titulo(catalogo, 'Python Básico')
    assert resultado is not None
    assert resultado['autor'] == 'Juan'