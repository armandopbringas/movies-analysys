"""
Script para cargar y realizar inspección inicial de datos de Netflix
"""

import pandas as pd
import numpy as np
from pathlib import Path


def load_netflix_data(file_path='../data/netflix.csv'):
    """
    Carga el dataset de Netflix
    
    Args:
        file_path (str): Ruta al archivo CSV
        
    Returns:
        pd.DataFrame: DataFrame con los datos cargados
    """
    try:
        df = pd.read_csv(file_path, parse_dates=['date_added'])
        print(f"✓ Dataset cargado exitosamente")
        print(f"  Dimensiones: {df.shape[0]} filas x {df.shape[1]} columnas")
        return df
    except FileNotFoundError:
        print(f"✗ Error: No se encontró el archivo en {file_path}")
        return None
    except Exception as e:
        print(f"✗ Error al cargar datos: {str(e)}")
        return None


def get_basic_info(df):
    """
    Obtiene información básica del DataFrame
    
    Args:
        df (pd.DataFrame): DataFrame a analizar
    """
    print("\n" + "="*50)
    print("INFORMACIÓN BÁSICA DEL DATASET")
    print("="*50)
    
    print(f"\nNúmero de registros: {len(df)}")
    print(f"Número de columnas: {len(df.columns)}")
    
    print("\nColumnas del dataset:")
    for i, col in enumerate(df.columns, 1):
        print(f"  {i}. {col} ({df[col].dtype})")
    
    print("\nPrimeras 5 filas:")
    print(df.head())
    
    print("\nÚltimas 5 filas:")
    print(df.tail())
    
    print("\nInformación detallada:")
    df.info()
    
    print("\nEstadísticas descriptivas:")
    print(df.describe(include='all'))


def check_missing_values(df):
    """
    Verifica valores faltantes en el DataFrame
    
    Args:
        df (pd.DataFrame): DataFrame a analizar
        
    Returns:
        pd.Series: Serie con conteo de valores nulos por columna
    """
    print("\n" + "="*50)
    print("VALORES FALTANTES")
    print("="*50)
    
    missing = df.isnull().sum()
    missing_pct = (missing / len(df)) * 100
    
    missing_df = pd.DataFrame({
        'Valores Nulos': missing,
        'Porcentaje': missing_pct
    })
    
    missing_df = missing_df[missing_df['Valores Nulos'] > 0].sort_values(
        'Valores Nulos', ascending=False
    )
    
    if len(missing_df) > 0:
        print("\nColumnas con valores faltantes:")
        print(missing_df)
    else:
        print("\n✓ No se encontraron valores faltantes")
    
    return missing


def get_unique_values(df, column):
    """
    Obtiene valores únicos de una columna
    
    Args:
        df (pd.DataFrame): DataFrame
        column (str): Nombre de la columna
        
    Returns:
        array: Valores únicos de la columna
    """
    if column in df.columns:
        unique_vals = df[column].unique()
        print(f"\nValores únicos en '{column}': {len(unique_vals)}")
        print(unique_vals[:10] if len(unique_vals) > 10 else unique_vals)
        return unique_vals
    else:
        print(f"✗ Columna '{column}' no encontrada")
        return None


def save_dataframe(df, file_path):
    """
    Guarda el DataFrame en formato pickle
    
    Args:
        df (pd.DataFrame): DataFrame a guardar
        file_path (str): Ruta donde guardar el archivo
    """
    try:
        df.to_pickle(file_path)
        print(f"\n✓ DataFrame guardado en: {file_path}")
    except Exception as e:
        print(f"\n✗ Error al guardar DataFrame: {str(e)}")


if __name__ == "__main__":
    # Cargar datos
    df = load_netflix_data('../data/netflix.csv')
    
    if df is not None:
        # Información básica
        get_basic_info(df)
        
        # Verificar valores faltantes
        check_missing_values(df)
        
        # Valores únicos en columnas clave
        get_unique_values(df, 'type')
        get_unique_values(df, 'rating')
        
        # Guardar DataFrame
        save_dataframe(df, '../data/df_original.pkl')
        
        print("\n" + "="*50)
        print("PROCESO COMPLETADO")
        print("="*50)
