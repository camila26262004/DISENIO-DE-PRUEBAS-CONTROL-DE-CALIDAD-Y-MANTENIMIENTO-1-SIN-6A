def busqueda_lineal_mala(lista, objetivo):
    """
    Version con anomalias de flujo de datos.
    """  
    variable_sin_uso = "Esta variable no se usa nunca"
    resultado = None
    resultado = -1
    if not lista:
        return resultado
    indice_temporal = 0
    for i in range(len(lista)):
        indice_temporal = i 
        if lista[i] == objetivo:
            
            return i
    if len(lista) > 0:
        calculo_innecesario = 100 / len(lista)
    return resultado
def buscar_libro_defectuoso(catalogo, titulo):
    """
    Versión con errores de flujo.
    """
    contador = 0
    contador = 10
    if not catalogo:
        return False
    libros_revisados = 0
    for libro in catalogo:
        libros_revisados += 1  
        if libro.get('titulo') == titulo:
            return libro
    if len(catalogo) == 0:
        return None
    elif len(catalogo) > 100:
        print("Catálogo muy grande")
    return None