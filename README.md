# 🎬 Netflix Movies Analysis Project

Análisis completo del catálogo de Netflix utilizando Python, Pandas, y herramientas de visualización.

## 📊 Descripción del Proyecto

Este proyecto analiza el dataset de Netflix disponible en [Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows), respondiendo preguntas clave sobre el contenido disponible en la plataforma.

## 🗂️ Estructura del Proyecto

```
movies-analysys/
├── data/                          # Datos del proyecto
│   ├── netflix.csv               # Dataset original
│   └── *.pkl                     # DataFrames procesados
├── notebooks/                     # Notebooks de análisis
│   ├── 01_load_and_inspect.ipynb # Carga e inspección inicial
│   ├── 02_cleaning.ipynb         # Limpieza de datos
│   ├── 03_exploratory_analysis.ipynb # Análisis exploratorio
│   ├── 04_visualization.ipynb    # Visualizaciones
│   └── 05_conclusions.ipynb      # Conclusiones
├── outputs/                       # Resultados del análisis
│   ├── figures/                  # Gráficos generados
│   └── insights.txt              # Insights principales
├── src/                          # Scripts de Python
│   ├── load_data.py
│   ├── cleaning.py
│   └── analysis.py
└── README.md                     # Este archivo
```

## 📈 Preguntas Respondidas

1. ✅ ¿Cuántos registros y columnas hay en el dataset?
2. ✅ ¿Qué columnas tienen valores faltantes?
3. ✅ ¿Cuántos programas de TV y películas hay?
4. ✅ ¿Cuántos títulos no tienen país especificado?
5. ✅ ¿Cuál fue la primera película en Netflix?
6. ✅ ¿Qué director tiene más títulos?
7. ✅ ¿Cuál es la película más larga y más corta?
8. ✅ ¿Cuál es la duración promedio de las películas?
9. ✅ ¿Qué países producen más series?
10. ✅ ¿En qué año Netflix estrenó más contenido colombiano?
11. ✅ ¿Qué directores colombianos tienen más títulos?
12. ✅ ¿Hay más contenido para adultos o niños/adolescentes?

## 🔍 Hallazgos Principales

### Distribución de Contenido
- **69.62%** Películas (6,131)
- **30.38%** Series (2,676)

### Duración Promedio
- **99.5 minutos** para películas
- Rango: 3 - 253 minutos

### Top 3 Países Productores de Series
1. 🇺🇸 Estados Unidos: 760 series
2. 🇬🇧 Reino Unido: 213 series
3. 🇯🇵 Japón: 169 series

### Audiencia
- **53.4%** Contenido para Niños/Adolescentes
- **46.6%** Contenido para Adultos

## 🛠️ Tecnologías Utilizadas

- **Python 3.8+**
- **Pandas**: Manipulación de datos
- **NumPy**: Cálculos numéricos
- **Matplotlib**: Visualización básica
- **Seaborn**: Visualización avanzada
- **Jupyter Notebook**: Análisis interactivo

## 📦 Instalación y Uso

### Requisitos Previos
```bash
pip install pandas numpy matplotlib seaborn jupyter
```

### Ejecutar el Análisis
```bash
# 1. Clonar el repositorio
git clone [url-del-repositorio]

# 2. Navegar al directorio
cd movies-analysys

# 3. Iniciar Jupyter Notebook
jupyter notebook

# 4. Ejecutar notebooks en orden:
#    - 01_load_and_inspect.ipynb
#    - 02_cleaning.ipynb
#    - 03_exploratory_analysis.ipynb
#    - 04_visualization.ipynb
#    - 05_conclusions.ipynb
```

## 📊 Visualizaciones Generadas

El proyecto genera las siguientes visualizaciones:

1. **distribucion_tipos.png** - Distribución de películas vs series
2. **sin_pais.png** - Contenido sin país especificado
3. **duracion_peliculas.png** - Distribución de duración
4. **top_paises_series.png** - Principales productores de series
5. **colombia_por_anio.png** - Tendencia de contenido colombiano
6. **audiencia.png** - Distribución por tipo de audiencia
7. **top_directores.png** - Directores con más títulos

## 📝 Notas Importantes

- El dataset contiene **8,807 registros** con 12 columnas
- Período analizado: **2008 - 2021**
- Algunas columnas presentan valores faltantes (especialmente 'director')
- Los datos han sido limpiados y procesados para el análisis

## 🎯 Próximos Pasos

- [ ] Análisis de tendencias temporales
- [ ] Predicción de géneros populares
- [ ] Análisis de sentimiento en descripciones
- [ ] Comparación con otras plataformas de streaming

## 👥 Autor

[Tu Nombre]

## 📄 Licencia

Este proyecto utiliza datos públicos de Kaggle y está disponible para fines educativos.

## 🙏 Agradecimientos

- Dataset proporcionado por [Shivam Bansal](https://www.kaggle.com/shivamb) en Kaggle
- Netflix por la disponibilidad de datos públicos

---

**Última actualización**: Enero 2026
