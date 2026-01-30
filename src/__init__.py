"""
Netflix Analysis Package

Este paquete contiene módulos para el análisis de datos de Netflix:
- load_data: Carga y inspección inicial de datos
- cleaning: Limpieza y procesamiento de datos
- analysis: Análisis exploratorio y generación de reportes
"""

__version__ = '1.0.0'
__author__ = 'Armando'

from .load_data import load_netflix_data, get_basic_info, check_missing_values
from .cleaning import clean_netflix_data, rename_columns_to_spanish
from .analysis import (
    analyze_content_distribution,
    analyze_movie_duration,
    analyze_top_series_countries,
    generate_summary_report
)

__all__ = [
    'load_netflix_data',
    'get_basic_info',
    'check_missing_values',
    'clean_netflix_data',
    'rename_columns_to_spanish',
    'analyze_content_distribution',
    'analyze_movie_duration',
    'analyze_top_series_countries',
    'generate_summary_report'
]
