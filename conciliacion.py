#programa de conciliaciones - Peralta

import pandas as pd
import os

print("=== AUTOMATIZADOR DE CONCILIACIONES ===")
print("Programa creado por Peralta\n")

# Obtener la carpeta donde está este script
carpeta_script = os.path.dirname(os.path.abspath(__file__))

# Rutas de los archivos
ruta_pagos_recibidos = os.path.join(carpeta_script, "pagos_recibidos.xlsx")
ruta_pagos_registrados = os.path.join(carpeta_script, "pagos_registrados.xlsx")

#leer los archivos Excel
try:
    pagos_recibidos_df = pd.read_excel(ruta_pagos_recibidos)
    pagos_registrados_df = pd.read_excel(ruta_pagos_registrados)

    print("Archivos Excel cargados exitosamente!\n")

except Exception as e:
    print("Error: No se encontraron los archivos:", e)
    print(f"Asegurate de que los archivos 'pagos_recibidos.xlsx' y 'pagos_registrados.xlsx' estén en: {carpeta_script}")
    exit()

#Mostrar resumen 
print("=== PAGOS RECIBIDOS: ===")
print(pagos_recibidos_df.head())
print("\n=== PAGOS REGISTRADOS: ===")
print(pagos_registrados_df.head())
print("_" * 70)

#Extraer solo columna de monto
pagos_recibidos = pagos_recibidos_df["Monto"].tolist()
pagos_registrados = pagos_registrados_df["Monto"].tolist()

#Buscar diferencias
diferencias_recibidos = [ p for p in pagos_recibidos if p not in pagos_registrados ]
diferencias_registrados = [ p for p in pagos_registrados if p not in pagos_recibidos ]

#resultados
if diferencias_recibidos:
    print("X Pagos RECIBIDOS que faltan registrar:", diferencias_recibidos)
else:
    print("✓ Todos los pagos recibidos están registrados correctamente.")

if diferencias_registrados:
    print("X Pagos REGISTRADOS que no se recibieron:", diferencias_registrados)
else:
    print("✓ Todos los pagos registrados coinciden con los recibidos.")

print(f"\nProceso de conciliación completado. Se encontraron {len(diferencias_recibidos)} diferencias en pagos recibidos y {len(diferencias_registrados)} diferencias en pagos registrados.")
print(f"Revisa los detalles anteriores para corregir las discrepancias y mantener tus registros financieros actualizados.")
