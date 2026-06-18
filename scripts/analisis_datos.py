# Script de analisis de datos climaticos
# Autor: Valentin Altube
# Rol: Paco (P2) - Desarrollador Tecnico
# SCRUM-4: Desarrollo del script de analisis de datos climaticos

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# Crear datos climaticos simulados
# Se generan datos de temperatura y precipitaciones para Buenos Aires 2023
np.random.seed(42)
meses = ['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic']
temperaturas = [28.5, 27.2, 24.8, 20.1, 15.3, 12.1, 11.8, 13.2, 16.5, 20.8, 24.1, 27.3]
precipitaciones = [120, 110, 95, 85, 70, 55, 50, 60, 75, 100, 115, 125]

# Crear DataFrame con los datos
df = pd.DataFrame({
    'mes': meses,
    'temperatura': temperaturas,
    'precipitacion': precipitaciones
})

# Guardar dataset en /datos
df.to_csv('datos/datos_climaticos.csv', index=False)
print("Dataset guardado en datos/datos_climaticos.csv")

# Calcular indicadores estadisticos
temp_promedio = df['temperatura'].mean()
temp_maxima = df['temperatura'].max()
temp_minima = df['temperatura'].min()
mes_max = df.loc[df['temperatura'].idxmax(), 'mes']
mes_min = df.loc[df['temperatura'].idxmin(), 'mes']
precip_promedio = df['precipitacion'].mean()

print(f"\n=== INDICADORES CLIMATICOS ===")
print(f"Temperatura promedio anual: {temp_promedio:.1f} C")
print(f"Temperatura maxima: {temp_maxima} C (mes: {mes_max})")
print(f"Temperatura minima: {temp_minima} C (mes: {mes_min})")
print(f"Precipitacion promedio mensual: {precip_promedio:.1f} mm")

# Generar grafico de evolucion de temperatura
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Grafico de temperatura
ax1.plot(df['mes'], df['temperatura'], marker='o', color='tomato', linewidth=2)
ax1.axhline(y=temp_promedio, color='gray', linestyle='--', label=f'Promedio: {temp_promedio:.1f}C')
ax1.set_title('Evolucion de Temperatura Mensual - Buenos Aires 2023')
ax1.set_ylabel('Temperatura (C)')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Grafico de precipitaciones
ax2.bar(df['mes'], df['precipitacion'], color='steelblue', alpha=0.7)
ax2.axhline(y=precip_promedio, color='gray', linestyle='--', label=f'Promedio: {precip_promedio:.1f}mm')
ax2.set_title('Precipitaciones Mensuales - Buenos Aires 2023')
ax2.set_ylabel('Precipitacion (mm)')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('resultados/grafico_climatico.png', dpi=150, bbox_inches='tight')
plt.show()
print("\nGrafico guardado en resultados/grafico_climatico.png")
