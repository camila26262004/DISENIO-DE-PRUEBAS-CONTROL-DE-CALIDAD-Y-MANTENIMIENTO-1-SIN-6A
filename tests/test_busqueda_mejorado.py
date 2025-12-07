import pytest
from src.busqueda_lineal import busqueda_lineal, buscar_libro_por_titulo
class TestBusquedaLinealMejorado:
    """mejorada con mas casos de prueba"""
    def test_lista_vacia(self):
        """Caso limite: lista vacia"""
        resultado = busqueda_lineal([], 10)
        assert resultado == -1
    def test_un_elemento_encontrado(self):
        """Lista con un solo elemento que existe"""
        resultado = busqueda_lineal([5], 5)
        assert resultado == 0
    def test_un_elemento_no_encontrado(self):
        """Lista con un solo elemento que no existe"""
        resultado = busqueda_lineal([5], 10)
        assert resultado == -1
    def test_primer_elemento(self):
        """Encuentra el primer elemento"""
        lista = [100, 200, 300]
        resultado = busqueda_lineal(lista, 100)
        assert resultado == 0
    def test_ultimo_elemento(self):
        """Encuentra el ultimo elemento"""
        lista = [100, 200, 300]
        resultado = busqueda_lineal(lista, 300)
        assert resultado == 2
    def test_elemento_medio(self):
        """Encuentra elemento en la mitad"""
        lista = [10, 20, 30, 40, 50]
        resultado = busqueda_lineal(lista, 30)
        assert resultado == 2
    def test_elemento_negativo(self):
        """Busqueda con numeros negativos"""
        lista = [-5, -3, 0, 2, 4]
        resultado = busqueda_lineal(lista, -3)
        assert resultado == 1
    def test_elementos_duplicados(self):
        """Retorna el primer indice si hay duplicados"""
        lista = [10, 20, 20, 30]
        resultado = busqueda_lineal(lista, 20)
        assert resultado == 1


class TestBuscarLibroMejorado:
    """Suite mejorada para busqueda de libros"""
    
    def test_catalogo_vacio(self):
        """Caso limite: catalogo vacio"""
        resultado = buscar_libro_por_titulo([], 'Cualquier libro')
        assert resultado is None
    
    def test_catalogo_none(self):
        """Caso limite: catalogo None"""
        resultado = buscar_libro_por_titulo(None, 'Libro')
        assert resultado is None
    
    def test_libro_no_existe(self):
        """Libro no existe en catalogo"""
        catalogo = [
            {'titulo': 'Libro A', 'autor': 'Autor 1'}
        ]
        resultado = buscar_libro_por_titulo(catalogo, 'Libro Z')
        assert resultado is None
    
    def test_libro_primer_posicion(self):
        """Libro en primera posicion"""
        catalogo = [
            {'titulo': 'Python', 'autor': 'Guido'},
            {'titulo': 'Java', 'autor': 'James'}
        ]
        resultado = buscar_libro_por_titulo(catalogo, 'Python')
        assert resultado['autor'] == 'Guido'
    
    def test_libro_ultima_posicion(self):
        """Libro en ultima posicion"""
        catalogo = [
            {'titulo': 'C++', 'autor': 'Bjarne'},
            {'titulo': 'Ruby', 'autor': 'Matz'}
        ]
        resultado = buscar_libro_por_titulo(catalogo, 'Ruby')
        assert resultado['autor'] == 'Matz'
    
    def test_multiples_libros(self):
        """Busqueda en catalogo grande"""
        catalogo = [
            {'titulo': f'Libro {i}', 'autor': f'Autor {i}'} 
            for i in range(10)
        ]
        resultado = buscar_libro_por_titulo(catalogo, 'Libro 5')
        assert resultado is not None
        assert resultado['autor'] == 'Autor 5'