# Spotify Data Analytics: Exploring Music Trends

Análisis exploratorio de datos musicales de Spotify para estudiar la popularidad de las canciones, las diferencias entre géneros y la relación entre distintas características de audio.

El proyecto combina **Python, SQL y PostgreSQL**, con el objetivo de transformar datos musicales en información útil y visualizaciones que permitan identificar patrones.

## Tecnologías utilizadas

- **Python:** Pandas, NumPy, Matplotlib y Seaborn.
- **SQL:** PostgreSQL.
- **Entorno de análisis:** Jupyter Notebook.
- **Visualización:** Power BI.
- **Control de versiones:** Git y GitHub.

## Dataset

Se utiliza el [Spotify Tracks Dataset](https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset), que contiene aproximadamente 114.000 registros y 114 géneros musicales.

También está disponible en [Kaggle](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset).

El dataset incluye información sobre las canciones, sus artistas, álbumes, géneros y características de audio como:

- `danceability`: facilidad para bailar.
- `energy`: intensidad y actividad.
- `valence`: positividad musical.
- `acousticness`: carácter acústico.
- `tempo`: velocidad de la canción.
- `popularity`: puntuación de popularidad.

La popularidad es una puntuación incluida en el dataset y no representa directamente el número de reproducciones reales.

## Estructura del proyecto

```text
spotify-data-analytics/
│
├── data/
│   ├── raw/                  # Dataset original
│   ├── processed/            # Dataset limpio
│   ├── results/              # Resultados del análisis en Python
│   └── sql_results/          # Exportaciones de consultas SQL
│
├── notebooks/
│   └── spotify_analysis.ipynb
│
├── sql/
│   ├── 01_create_table.sql
│   └── 02_analysis_queries.sql
│
├── src/
│   ├── clean_and_analyze.py
│   └── __init__.py
│
├── reports/                  # Gráficos y capturas del proyecto
├── import_spotify.py
├── test_connection.py
├── POWER_BI_GUIDE.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Proceso de análisis

### 1. Limpieza y preparación de datos

Se realizan tareas de preparación para mejorar la calidad del dataset:

- Eliminación de columnas de índice innecesarias.
- Identificación y tratamiento de valores nulos.
- Eliminación de registros duplicados exactos.
- Comprobación de identificadores y géneros repetidos.
- Conversión de la duración de milisegundos a minutos.
- Generación de un dataset limpio para posteriores análisis.

### 2. Análisis exploratorio con Python

A través de Jupyter Notebook se estudian diferentes aspectos del catálogo musical:

- Distribución de la popularidad.
- Popularidad media por género.
- Relación entre energía y bailabilidad.
- Duración de las canciones y popularidad.
- Comparación entre canciones explícitas y no explícitas.
- Características musicales medias de cada género.
- Comparación de características según el nivel de popularidad.
- Correlaciones entre variables musicales.

Las tablas agregadas se exportan en formato CSV para facilitar su reutilización.

### 3. Consultas SQL con PostgreSQL

Se utiliza PostgreSQL para almacenar y consultar los datos.

El proyecto incluye:
- Creación de la tabla de canciones.
- Importación del dataset limpio.
- Consultas de análisis y agregación.
- Exportación de resultados para su posterior utilización.

Los scripts SQL se encuentran en la carpeta `sql/`.

### 4. Visualización con Power BI

La siguiente fase del proyecto consiste en desarrollar un dashboard interactivo que permita explorar:

- Indicadores generales del catálogo.
- Popularidad por género.
- Características musicales.
- Relaciones entre variables.
- Comparaciones entre grupos de canciones.

Las instrucciones y propuestas de visualización están documentadas en `POWER_BI_GUIDE.md`.

## Preguntas de análisis

El proyecto busca responder a las siguientes preguntas:

1. ¿Qué géneros presentan una mayor popularidad media?
2. ¿Qué características musicales tienen las canciones más populares?
3. ¿Existe una relación entre energía y bailabilidad?
4. ¿Cómo se relaciona la duración con la popularidad?
5. ¿Existen diferencias entre canciones explícitas y no explícitas?
6. ¿Qué géneros presentan mayores niveles de energía y bailabilidad?

## Resultados y limitaciones

Los resultados deben interpretarse teniendo en cuenta algunas limitaciones:

- Correlación no implica causalidad.
- La popularidad no equivale a reproducciones reales.
- Los géneros tienen una representación aproximadamente equilibrada en el dataset original, por lo que su número de registros no debe interpretarse como cuota de mercado.
- Los resultados dependen de la muestra y de la fecha de recopilación del dataset.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd spotify-data-analytics
```

### 2. Instalar dependencias

```bash
python -m venv .venv
```

En Windows:

```bash
.venv\Scripts\activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

### 3. Añadir el dataset

Descargar el CSV desde la fuente original y guardarlo en:

```text
data/raw/spotify_tracks.csv
```

### 4. Ejecutar el análisis

Abrir el notebook:

```bash
jupyter notebook notebooks/spotify_analysis.ipynb
```

Ejecutar las celdas en orden para reproducir el análisis exploratorio y generar las tablas de resultados.

### 5. PostgreSQL

Crear una base de datos PostgreSQL, importar el CSV limpio y ejecutar los scripts SQL incluidos en el repositorio.

### 6. Power BI

Importar el CSV limpio en Power BI Desktop y seguir las indicaciones de `POWER_BI_GUIDE.md`.

---

**Proyecto personal de portfolio — Data Analytics**

Python · SQL · PostgreSQL · Power BI