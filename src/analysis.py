"""
Script para análisis exploratorio de datos de Netflix
"""

import pandas as pd
import numpy as np


def analyze_content_distribution(df):
    """
    Analiza la distribución de tipos de contenido
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
        
    Returns:
        pd.Series: Conteo de tipos
    """
    print("\n" + "="*50)
    print("DISTRIBUCIÓN DE CONTENIDO")
    print("="*50)
    
    content_count = df['tipo'].value_counts()
    content_pct = df['tipo'].value_counts(normalize=True) * 100
    
    print("\nConteo:")
    print(content_count)
    print("\nPorcentaje:")
    print(content_pct.round(2))
    
    return content_count


def analyze_missing_country(df):
    """
    Analiza registros sin país especificado
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
        
    Returns:
        pd.DataFrame: Registros sin país
    """
    print("\n" + "="*50)
    print("ANÁLISIS DE REGISTROS SIN PAÍS")
    print("="*50)
    
    df_sin_pais = df[df['pais'].isna()]
    
    print(f"\nTotal de registros sin país: {len(df_sin_pais)}")
    print("\nDistribución por tipo:")
    print(df_sin_pais['tipo'].value_counts())
    
    return df_sin_pais


def find_first_movie(df):
    """
    Encuentra la primera película agregada a Netflix
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
        
    Returns:
        pd.Series: Información de la primera película
    """
    print("\n" + "="*50)
    print("PRIMERA PELÍCULA EN NETFLIX")
    print("="*50)
    
    df_movies = df[df['tipo'] == 'Movie'].copy()
    first_movie = df_movies.loc[df_movies['fecha_disponibilizacion'].idxmin()]
    
    print(f"\nTítulo: {first_movie['titulo']}")
    print(f"Fecha: {first_movie['fecha_disponibilizacion']}")
    print(f"País: {first_movie['pais']}")
    
    return first_movie


def find_top_director(df):
    """
    Encuentra el director con más títulos
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
        
    Returns:
        str: Nombre del director principal
    """
    print("\n" + "="*50)
    print("DIRECTOR CON MÁS TÍTULOS")
    print("="*50)
    
    directors = df['director'].value_counts()
    top_director = directors.index[0]
    
    print(f"\nDirector: {top_director}")
    print(f"Número de títulos: {directors.iloc[0]}")
    
    # Información adicional del director
    director_titles = df[df['director'] == top_director]
    print(f"\nPaíses de producción:")
    print(director_titles['pais'].value_counts())
    
    return top_director


def analyze_movie_duration(df):
    """
    Analiza la duración de las películas
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
        
    Returns:
        dict: Estadísticas de duración
    """
    print("\n" + "="*50)
    print("ANÁLISIS DE DURACIÓN DE PELÍCULAS")
    print("="*50)
    
    df_movies = df[df['tipo'] == 'Movie'].copy()
    df_movies['duracion_min'] = df_movies['duracion'].str.replace(' min', '').astype(int)
    
    stats = {
        'promedio': df_movies['duracion_min'].mean(),
        'minima': df_movies['duracion_min'].min(),
        'maxima': df_movies['duracion_min'].max(),
        'mediana': df_movies['duracion_min'].median(),
        'std': df_movies['duracion_min'].std()
    }
    
    print(f"\nDuración promedio: {stats['promedio']:.1f} minutos")
    print(f"Duración mínima: {stats['minima']} minutos")
    print(f"Duración máxima: {stats['maxima']} minutos")
    print(f"Mediana: {stats['mediana']:.1f} minutos")
    print(f"Desviación estándar: {stats['std']:.1f} minutos")
    
    # Películas extremas
    longest = df_movies.loc[df_movies['duracion_min'].idxmax()]
    shortest = df_movies.loc[df_movies['duracion_min'].idxmin()]
    
    print(f"\nPelícula más larga: {longest['titulo']} ({longest['duracion']})")
    print(f"Película más corta: {shortest['titulo']} ({shortest['duracion']})")
    
    return stats


def analyze_top_series_countries(df, top_n=3):
    """
    Analiza los principales países productores de series
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
        top_n (int): Número de países a mostrar
        
    Returns:
        pd.Series: Top países
    """
    print("\n" + "="*50)
    print(f"TOP {top_n} PAÍSES PRODUCTORES DE SERIES")
    print("="*50)
    
    df_series = df[df['tipo'] == 'TV Show'].copy()
    top_countries = df_series['pais'].value_counts(dropna=True).head(top_n)
    
    print("\nRanking:")
    for i, (country, count) in enumerate(top_countries.items(), 1):
        pct = (count / len(df_series)) * 100
        print(f"{i}. {country}: {count} series ({pct:.1f}%)")
    
    return top_countries


def analyze_colombian_content(df):
    """
    Analiza el contenido colombiano
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
        
    Returns:
        pd.DataFrame: Contenido colombiano
    """
    print("\n" + "="*50)
    print("ANÁLISIS DE CONTENIDO COLOMBIANO")
    print("="*50)
    
    df_colombia = df[df['pais'].str.contains('Colombia', na=False)].copy()
    
    print(f"\nTotal de títulos colombianos: {len(df_colombia)}")
    
    # Por año
    releases_by_year = df_colombia['fecha_disponibilizacion'].dt.year.value_counts().sort_index()
    top_year = releases_by_year.idxmax()
    
    print(f"\nAño con más estrenos: {top_year} ({releases_by_year.max()} títulos)")
    
    # Directores colombianos
    directors_co = df_colombia['director'].value_counts(dropna=True)
    if len(directors_co) > 0:
        print(f"\nDirector principal: {directors_co.index[0]} ({directors_co.iloc[0]} títulos)")
    
    # Por tipo
    print("\nDistribución por tipo:")
    print(df_colombia['tipo'].value_counts())
    
    return df_colombia


def analyze_audience_content(df):
    """
    Analiza contenido por tipo de audiencia
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
        
    Returns:
        dict: Conteo por audiencia
    """
    print("\n" + "="*50)
    print("ANÁLISIS POR TIPO DE AUDIENCIA")
    print("="*50)
    
    # Definir categorías
    adultos = ['TV-MA', 'R', 'NR']
    ninos_adolescentes = ['TV-14', 'TV-PG', 'PG-13', 'TV-Y7', 'TV-Y', 'PG', 'TV-G', 'G']
    
    contenido_adultos = len(df[df['clasificacion'].isin(adultos)])
    contenido_ninos = len(df[df['clasificacion'].isin(ninos_adolescentes)])
    
    total = contenido_adultos + contenido_ninos
    pct_adultos = (contenido_adultos / total) * 100 if total > 0 else 0
    pct_ninos = (contenido_ninos / total) * 100 if total > 0 else 0
    
    print(f"\nContenido para adultos: {contenido_adultos} ({pct_adultos:.1f}%)")
    print(f"Contenido para niños/adolescentes: {contenido_ninos} ({pct_ninos:.1f}%)")
    
    if contenido_ninos > contenido_adultos:
        print("\n✓ Hay MÁS contenido para niños y adolescentes")
    else:
        print("\n✓ Hay MÁS contenido para adultos")
    
    return {
        'adultos': contenido_adultos,
        'ninos_adolescentes': contenido_ninos
    }


def generate_summary_report(df):
    """
    Genera un reporte resumen completo
    
    Args:
        df (pd.DataFrame): DataFrame de Netflix
    """
    print("\n" + "="*60)
    print(" "*15 + "REPORTE RESUMEN")
    print("="*60)
    
    print(f"\nTotal de registros: {len(df)}")
    print(f"Total de columnas: {len(df.columns)}")
    print(f"Período: {df['fecha_disponibilizacion'].min()} - {df['fecha_disponibilizacion'].max()}")
    
    # Ejecutar todos los análisis
    analyze_content_distribution(df)
    analyze_missing_country(df)
    find_first_movie(df)
    find_top_director(df)
    analyze_movie_duration(df)
    analyze_top_series_countries(df)
    analyze_colombian_content(df)
    analyze_audience_content(df)
    
    print("\n" + "="*60)
    print("FIN DEL REPORTE")
    print("="*60)


if __name__ == "__main__":
    # Cargar datos limpios
    print("Cargando datos limpios...")
    df = pd.read_pickle('../data/df_limpio.pkl')
    
    # Generar reporte completo
    generate_summary_report(df)
    
    # Guardar DataFrames procesados
    df_peliculas = df[df['tipo'] == 'Movie'].copy()
    df_peliculas['duracion_min'] = df_peliculas['duracion'].str.replace(' min', '').astype(int)
    
    df_series = df[df['tipo'] == 'TV Show'].copy()
    
    df_colombia = df[df['pais'].str.contains('Colombia', na=False)].copy()
    
    df.to_pickle('../data/df_analizado.pkl')
    df_peliculas.to_pickle('../data/df_peliculas.pkl')
    df_series.to_pickle('../data/df_series.pkl')
    df_colombia.to_pickle('../data/df_colombia.pkl')
    
    print("\n✓ DataFrames procesados guardados exitosamente")
