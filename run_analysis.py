#!/usr/bin/env python3
"""
Script principal para ejecutar todo el pipeline de análisis de Netflix
"""

import sys
import os

# Añadir el directorio src al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from load_data import load_netflix_data, get_basic_info, check_missing_values, save_dataframe
from cleaning import clean_netflix_data, save_clean_data
from analysis import generate_summary_report


def main():
    """
    Ejecuta el pipeline completo de análisis
    """
    print("="*60)
    print(" "*10 + "NETFLIX DATA ANALYSIS PIPELINE")
    print("="*60)
    
    # Paso 1: Cargar datos
    print("\n[PASO 1/3] Cargando datos...")
    df = load_netflix_data('data/netflix.csv')
    
    if df is None:
        print("✗ Error: No se pudo cargar el dataset")
        return
    
    # Información básica
    get_basic_info(df)
    check_missing_values(df)
    
    # Guardar DataFrame original
    save_dataframe(df, 'data/df_original.pkl')
    
    # Paso 2: Limpiar datos
    print("\n[PASO 2/3] Limpiando datos...")
    df_clean = clean_netflix_data(df)
    save_clean_data(df_clean, 'data/df_limpio.pkl')
    
    # Paso 3: Análisis
    print("\n[PASO 3/3] Ejecutando análisis...")
    generate_summary_report(df_clean)
    
    print("\n" + "="*60)
    print(" "*15 + "PIPELINE COMPLETADO")
    print("="*60)
    print("\n✓ Todos los procesos ejecutados exitosamente")
    print("\nPróximos pasos:")
    print("  1. Revisar los notebooks en notebooks/ para análisis detallado")
    print("  2. Ejecutar 04_visualization.ipynb para generar gráficos")
    print("  3. Ver conclusiones en 05_conclusions.ipynb")
    print("\nArchivos generados:")
    print("  - data/df_original.pkl")
    print("  - data/df_limpio.pkl")
    print("  - data/df_analizado.pkl")
    print("  - data/df_peliculas.pkl")
    print("  - data/df_series.pkl")
    print("  - data/df_colombia.pkl")


if __name__ == "__main__":
    main()
