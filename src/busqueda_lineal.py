def busqueda_lineal(lista, objetivo):
    """
    Busca un elemento en una lista usando busqueda lineal.
    Retorna el indice si lo encuentra, -1 si no.
    """
    if not lista:
        return -1
    
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    
    return -1


def buscar_libro_por_titulo(catalogo, titulo):
    """
    Busca un libro en el catalogo por titulo.
    Retorna el libro si existe, none si no.
    """
    if not catalogo:
        return None
    
    for libro in catalogo:
        if libro.get('titulo') == titulo:
            return libro
    
    return None