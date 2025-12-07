
import pandas as pd
from pyDOE3 import fullfact


factores = {
    'Tipo_Usuario': ['Estudiante', 'Profesor', 'Personal', 'Visitante', 'Alumno_Posgrado'],
    'Categoria_Libro': ['Ficcion', 'Tecnico', 'Referencia', 'Revista', 'Tesis'],
    'Duracion': ['1_dia', '3_dias', '7_dias', '15_dias', '30_dias'],
    'Estado_Usuario': ['Activo', 'Con_multa', 'Suspendido', 'Nuevo', 'VIP'],
    'Ubicacion': ['Sala_lectura', 'Prestamo_domicilio', 'Digital', 'Reservado']
}


niveles = [len(v) for v in factores.values()]
matriz = fullfact(niveles)

df = pd.DataFrame(matriz, columns=factores.keys())


for col, valores in factores.items():
    df[col] = df[col].astype(int).map(lambda x: valores[x])


df.to_csv('reports/doe_matriz.csv', index=False)
print(f" Matriz DOE generada: {len(df)} combinaciones")
print(f" Guardado en: reports/doe_matriz.csv")
print("\nPrimeras 5 combinaciones:")
print(df.head())