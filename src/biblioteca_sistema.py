def puede_prestar_libro(tipo_usuario, categoria_libro, duracion, estado_usuario, ubicacion):
    """
    Simula las reglas de negocio para prestamo de libros.
    Retorna True si se puede prestar, False si no.
    """
    if estado_usuario == 'Suspendido':
        return False
    if categoria_libro == 'Referencia' and ubicacion != 'Sala_lectura':
        return False 
    if tipo_usuario == 'Visitante' and ubicacion != 'Sala_lectura':
        return False
    if estado_usuario == 'Con_multa' and duracion != '1_dia':
        return False
    if categoria_libro == 'Tesis':
        if tipo_usuario not in ['Profesor', 'Alumno_Posgrado']:
            return False   
    if duracion == '30_dias':
        if tipo_usuario not in ['Profesor'] and estado_usuario != 'VIP':
            return False 
    if ubicacion == 'Digital' and estado_usuario != 'Activo':
        return False
    
    return True

def calcular_fecha_devolucion(duracion):
    """Calcula dias de prestamo segun duracion"""
    duraciones = {
        '1_dia': 1,
        '3_dias': 3,
        '7_dias': 7,
        '15_dias': 15,
        '30_dias': 30
    }
    return duraciones.get(duracion, 0)