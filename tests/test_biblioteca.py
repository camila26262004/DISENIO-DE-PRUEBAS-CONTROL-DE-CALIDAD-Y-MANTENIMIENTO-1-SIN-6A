import pytest
from src.biblioteca_sistema import puede_prestar_libro, calcular_fecha_devolucion


class TestPrestamoLibros:
    """Pruebas del sistema de préstamo"""
    
    def test_usuario_suspendido_no_puede_prestar(self):
        """Usuario suspendido no puede pedir préstamos"""
        resultado = puede_prestar_libro(
            'Estudiante', 'Ficcion', '7_dias', 'Suspendido', 'Prestamo_domicilio'
        )
        assert resultado == False
    
    def test_referencia_solo_sala(self):
        """Libros de referencia solo en sala de lectura"""
        resultado = puede_prestar_libro(
            'Estudiante', 'Referencia', '1_dia', 'Activo', 'Prestamo_domicilio'
        )
        assert resultado == False
        
        # Pero sí en sala de lectura
        resultado_sala = puede_prestar_libro(
            'Estudiante', 'Referencia', '1_dia', 'Activo', 'Sala_lectura'
        )
        assert resultado_sala == True
    
    def test_visitante_solo_sala(self):
        """Visitantes solo pueden usar sala de lectura"""
        resultado = puede_prestar_libro(
            'Visitante', 'Ficcion', '1_dia', 'Activo', 'Prestamo_domicilio'
        )
        assert resultado == False
    
    def test_multa_solo_un_dia(self):
        """Usuarios con multa solo préstamos de 1 día"""
        resultado = puede_prestar_libro(
            'Estudiante', 'Ficcion', '7_dias', 'Con_multa', 'Prestamo_domicilio'
        )
        assert resultado == False
        
        # Pero sí 1 día
        resultado_ok = puede_prestar_libro(
            'Estudiante', 'Ficcion', '1_dia', 'Con_multa', 'Prestamo_domicilio'
        )
        assert resultado_ok == True
    
    def test_tesis_solo_profesores_posgrado(self):
        """Tesis solo para profesores y alumnos de posgrado"""
        resultado_estudiante = puede_prestar_libro(
            'Estudiante', 'Tesis', '7_dias', 'Activo', 'Prestamo_domicilio'
        )
        assert resultado_estudiante == False
        
        resultado_profesor = puede_prestar_libro(
            'Profesor', 'Tesis', '7_dias', 'Activo', 'Prestamo_domicilio'
        )
        assert resultado_profesor == True
    
    def test_30_dias_solo_vip_profesores(self):
        """Préstamos de 30 días solo para VIP y profesores"""
        resultado = puede_prestar_libro(
            'Estudiante', 'Ficcion', '30_dias', 'Activo', 'Prestamo_domicilio'
        )
        assert resultado == False
        
        resultado_profesor = puede_prestar_libro(
            'Profesor', 'Ficcion', '30_dias', 'Activo', 'Prestamo_domicilio'
        )
        assert resultado_profesor == True
    
    def test_digital_solo_activos(self):
        """Digital solo para usuarios activos"""
        resultado = puede_prestar_libro(
            'Estudiante', 'Ficcion', '7_dias', 'Con_multa', 'Digital'
        )
        assert resultado == False
    
    def test_prestamo_normal_exitoso(self):
        """Préstamo normal exitoso"""
        resultado = puede_prestar_libro(
            'Estudiante', 'Ficcion', '7_dias', 'Activo', 'Prestamo_domicilio'
        )
        assert resultado == True


class TestCalculoFechas:
    """Pruebas de cálculo de fechas"""
    
    def test_duraciones_validas(self):
        """Verifica todas las duraciones"""
        assert calcular_fecha_devolucion('1_dia') == 1
        assert calcular_fecha_devolucion('3_dias') == 3
        assert calcular_fecha_devolucion('7_dias') == 7
        assert calcular_fecha_devolucion('15_dias') == 15
        assert calcular_fecha_devolucion('30_dias') == 30
    
    def test_duracion_invalida(self):
        """Duración no válida retorna 0"""
        assert calcular_fecha_devolucion('100_dias') == 0