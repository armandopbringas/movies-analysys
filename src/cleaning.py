"""
Script para limpieza y procesamiento de datos de Netflix
"""

import pandas as pd
import numpy as np


def rename_columns_to_spanish(df):
    """
    Renombra las columnas del DataFrame al español
    
    Args:
        df (pd.DataFrame): DataFrame original
        
    Returns:
        pd.DataFrame: DataFrame con columnas renombradas
    """
    column_mapping = {
        'show_id': 'id',
        'type': 'tipo',
        'title': 'titulo',
        'director': 'director',
        'cast': 'elenco',
        'country': 'pais',
        'date_added': 'fecha_disponibilizacion',
        'release_year': 'anio_lanzamiento',
        'rating': 'clasificacion',
        'duration': 'duracion',
        'listed_in': 'genero',
        'description': 'descripcion'
    }
    
    df_renamed = df.rename(columns=column_mapping)
    print("✓ Columnas renombradas al español")
    return df_renamed


def identify_incorrect_ratings(df):
    """
    Identifica registros con clasificaciones incorrectas
    
    Args:
        df (pd.DataFrame): DataFrame a analizar
        
    Returns:
        list: Índices de registros con clasificaciones incorrectas
    """
    incorrect_indices = df[
        df['clasificacion'].str.contains('min', na=False)
    ].index.tolist()
    
    if incorrect_indices:
        print(f"\n⚠ Encontrados {len(incorrect_indices)} registros con clasificación incorrecta:")
        print(f"  Índices: {incorrect_indices}")
        return incorrect_indices
    else:
        print("\n✓ No se encontraron clasificaciones incorrectas")
        return []


def fix_incorrect_ratings(df):
    """
    Corrige registros con clasificaciones incorrectas
    
    Args:
        df (pd.DataFrame): DataFrame a corregir
        
    Returns:
        pd.DataFrame: DataFrame corregido
    """
    incorrect_indices = identify_incorrect_ratings(df)
    
    if incorrect_indices:
        for idx in incorrect_indices:
            # Mover el valor de clasificacion a duracion
            df.loc[idx, 'duracion'] = df.loc[idx, 'clasificacion']
            df.loc[idx, 'clasificacion'] = np.nan
        
        print(f"✓ {len(incorrect_indices)} registros corregidos")
    
    return df


def get_data_quality_report(df):
    """
    Genera un reporte de calidad de datos
    
    Args:
        df (pd.DataFrame): DataFrame a analizar
    """
    print("\n" + "="*50)
    print("REPORTE DE CALIDAD DE DATOS")
    print("="*50)
    
    # Valores nulos
    print("\nVALORES NULOS:")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df)) * 100
    
    for col in df.columns:
        if missing[col] > 0:
            print(f"  {col}: {missing[col]} ({missing_pct[col]:.2f}%)")
    
    # Duplicados
    duplicates = df.duplicated().sum()
    print(f"\nREGISTROS DUPLICADOS: {duplicates}")
    
    # Valores únicos por columna
    print("\nVALORES ÚNICOS POR COLUMNA:")
    for col in df.columns:
        unique_count = df[col].nunique()
        print(f"  {col}: {unique_count}")


def clean_netflix_data(df):
    """
    Ejecuta todo el proceso de limpieza
    
    Args:
        df (pd.DataFrame): DataFrame original
        
    Returns:
        pd.DataFrame: DataFrame limpio
    """
    print("Iniciando proceso de limpieza...")
    
    # Crear copia
    df_clean = df.copy()
    
    # Renombrar columnas
    df_clean = rename_columns_to_spanish(df_clean)
    
    # Corregir clasificaciones incorrectas
    df_clean = fix_incorrect_ratings(df_clean)
    
    # Reporte de calidad
    get_data_quality_report(df_clean)
    
    print("\n✓ Proceso de limpieza completado")
    
    return df_clean


def save_clean_data(df, file_path='../data/df_limpio.pkl'):
    """
    Guarda el DataFrame limpio
    
    Args:
        df (pd.DataFrame): DataFrame limpio
        file_path (str): Ruta donde guardar
    """
    try:
        df.to_pickle(file_path)
        print(f"\n✓ DataFrame limpio guardado en: {file_path}")
    except Exception as e:
        print(f"\n✗ Error al guardar: {str(e)}")


if __name__ == "__main__":
    # Cargar datos originales
    print("Cargando datos originales...")
    df = pd.read_pickle('../data/df_original.pkl')
    
    # Limpiar datos
    df_clean = clean_netflix_data(df)
    
    # Guardar datos limpios
    save_clean_data(df_clean)
    
    print("\n" + "="*50)
    print("LIMPIEZA COMPLETADA")
    print("="*50)
