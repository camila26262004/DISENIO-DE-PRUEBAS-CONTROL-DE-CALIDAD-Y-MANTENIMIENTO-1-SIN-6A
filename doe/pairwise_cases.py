
import pandas as pd
from allpairspy import AllPairs

factores = {
    'Tipo_Usuario': ['Estudiante', 'Profesor', 'Personal', 'Visitante', 'Alumno_Posgrado'],
    'Categoria_Libro': ['Ficcion', 'Tecnico', 'Referencia', 'Revista', 'Tesis'],
    'Duracion': ['1_dia', '3_dias', '7_dias', '15_dias', '30_dias'],
    'Estado_Usuario': ['Activo', 'Con_multa', 'Suspendido', 'Nuevo', 'VIP'],
    'Ubicacion': ['Sala_lectura', 'Prestamo_domicilio', 'Digital', 'Reservado']
}

parametros = [factores[k] for k in factores.keys()]
casos_pairwise = []

print("Generando casos pairwise...")
for i, combinacion in enumerate(AllPairs(parametros)):
    casos_pairwise.append(combinacion)

df_pairwise = pd.DataFrame(casos_pairwise, columns=factores.keys())

df_pairwise.to_csv('reports/pairwise_casos.csv', index=False)

print(f"Casos pairwise generados: {len(df_pairwise)} casos")
print(f"Guardado en: reports/pairwise_casos.csv")
print(f"Reducción: De {5*5*5*5*4} combinaciones completas a {len(df_pairwise)} casos")
print("\nPrimeros 10 casos:")
print(df_pairwise.head(10))