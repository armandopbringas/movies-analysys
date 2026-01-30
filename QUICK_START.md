# Guía de Uso Rápido - Netflix Analysis Project

## 🚀 Inicio Rápido

### 1. Instalación de Dependencias
```bash
pip install -r requirements.txt
```

### 2. Tres Formas de Ejecutar el Análisis

#### Opción A: Ejecutar Pipeline Completo (Recomendado para primera vez)
```bash
python run_analysis.py
```
Este script ejecutará automáticamente:
- Carga de datos
- Limpieza de datos
- Análisis exploratorio completo
- Generación de DataFrames procesados

#### Opción B: Ejecutar Scripts Individuales
```bash
# 1. Cargar datos
cd src
python load_data.py

# 2. Limpiar datos
python cleaning.py

# 3. Análisis
python analysis.py
```

#### Opción C: Usar Notebooks (Recomendado para análisis interactivo)
```bash
jupyter notebook
```
Luego ejecutar los notebooks en orden:
1. `01_load_and_inspect.ipynb`
2. `02_cleaning.ipynb`
3. `03_exploratory_analysis.ipynb`
4. `04_visualization.ipynb`
5. `05_conclusions.ipynb`

## 📊 Archivos Generados

Después de ejecutar el análisis, se crearán los siguientes archivos en `data/`:
- `df_original.pkl` - DataFrame original cargado
- `df_limpio.pkl` - DataFrame después de limpieza
- `df_analizado.pkl` - DataFrame con análisis completo
- `df_peliculas.pkl` - Solo películas
- `df_series.pkl` - Solo series
- `df_colombia.pkl` - Solo contenido colombiano

## 🎨 Visualizaciones

Para generar gráficos, ejecutar el notebook:
```bash
jupyter notebook notebooks/04_visualization.ipynb
```

Los gráficos se guardarán en `outputs/figures/`:
- `distribucion_tipos.png`
- `sin_pais.png`
- `duracion_peliculas.png`
- `top_paises_series.png`
- `colombia_por_anio.png`
- `audiencia.png`
- `top_directores.png`

## 📖 Documentación

- **README.md** - Documentación principal del proyecto
- **CHANGELOG.md** - Registro de cambios
- **QUICK_START.md** - Este archivo

## 🔧 Uso de Módulos Python

También puedes importar las funciones en tus propios scripts:

```python
from src import load_netflix_data, clean_netflix_data, generate_summary_report

# Cargar datos
df = load_netflix_data('data/netflix.csv')

# Limpiar
df_clean = clean_netflix_data(df)

# Generar reporte
generate_summary_report(df_clean)
```

## 💡 Tips

1. **Primera vez**: Ejecuta `run_analysis.py` para generar todos los archivos necesarios
2. **Análisis visual**: Usa los notebooks para exploración interactiva
3. **Automatización**: Usa los scripts Python para integrar en otros proyectos
4. **Personalización**: Modifica los notebooks según tus necesidades

## ⚠️ Solución de Problemas

### Error: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Error: "FileNotFoundError: netflix.csv"
Asegúrate de que el archivo `netflix.csv` está en la carpeta `data/`

### Error al importar módulos
Ejecuta los scripts desde la raíz del proyecto:
```bash
python run_analysis.py  # NO: cd src && python run_analysis.py
```

## 📞 Ayuda

Si tienes problemas:
1. Verifica que todas las dependencias estén instaladas
2. Asegúrate de estar en la raíz del proyecto
3. Revisa que el archivo netflix.csv esté en data/
4. Consulta los ejemplos en los notebooks

---
**¡Disfruta del análisis!** 🎬📊
