# Changelog

Todos los cambios notables en este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto se adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [1.0.0] - 2026-01-30

### Añadido
- Estructura completa del proyecto con notebooks organizados
- 5 notebooks de Jupyter para análisis secuencial:
  - 01_load_and_inspect.ipynb - Carga e inspección inicial
  - 02_cleaning.ipynb - Limpieza de datos
  - 03_exploratory_analysis.ipynb - Análisis exploratorio
  - 04_visualization.ipynb - Visualizaciones
  - 05_conclusions.ipynb - Conclusiones
  
- Scripts Python en carpeta src/:
  - load_data.py - Funciones de carga de datos
  - cleaning.py - Funciones de limpieza
  - analysis.py - Funciones de análisis
  - __init__.py - Inicializador del paquete
  
- Archivos de configuración:
  - requirements.txt - Dependencias del proyecto
  - .gitignore - Archivos a ignorar en git
  - run_analysis.py - Script principal para ejecutar todo el pipeline
  
- Documentación:
  - README.md completo con instrucciones de uso
  - CHANGELOG.md para registro de cambios
  
- Estructura de carpetas:
  - data/ - Datos del proyecto
  - outputs/ - Resultados del análisis
  - outputs/figures/ - Gráficos generados
  
### Migrado
- Contenido del notebook original analisis_netflix.ipynb distribuido en notebooks especializados
- Dataset netflix.csv copiado a la estructura del proyecto

### Preguntas Respondidas
1. ✅ ¿Cuántos registros y columnas hay? (8,807 registros, 12 columnas)
2. ✅ ¿Columnas con valores faltantes? (director, pais, elenco, etc.)
3. ✅ ¿Distribución de contenido? (69.6% películas, 30.4% series)
4. ✅ ¿Registros sin país? (831 total)
5. ✅ ¿Primera película? (To and From New York, 2008)
6. ✅ ¿Director con más títulos? (Rajiv Chilaka, 19 títulos)
7. ✅ ¿Película más larga/corta? (253 min / 3 min)
8. ✅ ¿Duración promedio? (99.5 minutos)
9. ✅ ¿Top países series? (USA, UK, Japón)
10. ✅ ¿Año más estrenos Colombia? (2018, 15 títulos)
11. ✅ ¿Director colombiano principal? (Fernando Ayllón, 4 títulos)
12. ✅ ¿Contenido adultos vs niños? (Más para niños/adolescentes)

## [Unreleased]

### Por hacer
- [ ] Agregar tests unitarios
- [ ] Implementar análisis de tendencias temporales
- [ ] Crear dashboard interactivo
- [ ] Agregar análisis de géneros
- [ ] Implementar sistema de recomendaciones
- [ ] Añadir comparación con otras plataformas
