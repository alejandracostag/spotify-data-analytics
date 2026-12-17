# 🎧 Spotify Data Analytics
### Explorando tendencias musicales mediante análisis de datos

![Python](https://img.shields.io/badge/Python-527FA6?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-D81A67?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-9B5DE5?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-DD4E28?style=for-the-badge&logo=matplotlib&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F49AA2?style=for-the-badge&logo=jupyter&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-770523?style=for-the-badge)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-527FA6?style=for-the-badge&logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-D0D996?style=for-the-badge&logo=powerbi&logoColor=333333)
![Git](https://img.shields.io/badge/Git-DD4E28?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-424B57?style=for-the-badge&logo=github&logoColor=white)

Proyecto de análisis exploratorio de datos musicales de Spotify utilizando **Python, SQL, PostgreSQL y Power BI**.

A través de la limpieza, transformación y visualización de más de **113.000 registros musicales**, se estudian patrones de popularidad y características sonoras para descubrir diferencias entre géneros musicales.

---

## Dashboard de Power BI

El proyecto incluye un dashboard interactivo dividido en tres páginas:

### 01. Overview

Visión general del dataset mediante indicadores principales, popularidad por género y relaciones entre características musicales.

![Overview del dashboard](reports/screenshots/01_overview.png)

### 02. Audio Features

Análisis de las características musicales: energía, bailabilidad, valencia y acústica. Comparación de perfiles sonoros entre géneros.

![Audio Features del dashboard](reports/screenshots/02_audio_features.png)

### 03. Popularity & Genres

Análisis de popularidad, ranking de géneros, canciones más populares, contenido explícito y mapas de calor.

![Popularity & Genres del dashboard](reports/screenshots/03_popularity_genres.png)

---

## Fuente de los datos

Para desarrollar este proyecto se ha utilizado el dataset **Spotify Tracks Dataset**, creado y publicado por **Maharshi Pandya**.

- **Hugging Face:** https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset
- **Kaggle:** https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset

El dataset original contiene aproximadamente 114.000 registros musicales y 114 géneros, junto con información sobre canciones, artistas, álbumes y características de audio.

Los datos utilizados han sido limpiados y procesados antes de realizar los análisis.

---

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Limpieza, procesamiento y análisis |
| Pandas y NumPy | Manipulación de datos |
| Matplotlib y Seaborn | Visualización |
| Jupyter Notebook | Análisis exploratorio |
| SQL | Consultas y análisis de datos |
| PostgreSQL | Gestión de bases de datos |
| Power BI | Dashboard interactivo |
| Git y GitHub | Control de versiones |

---

## Desarrollo del proyecto

### 1. Limpieza y preparación de datos

- Eliminación de registros duplicados.
- Tratamiento de valores nulos.
- Revisión y conversión de tipos de datos.
- Creación de variables derivadas, como duración en minutos y grupos de popularidad.

### 2. Análisis exploratorio con Python

- Distribución de popularidad.
- Comparación de popularidad entre géneros.
- Análisis de características musicales.
- Estudio de correlaciones.
- Comparación entre canciones explícitas y no explícitas.

### 3. Análisis con SQL y PostgreSQL

- Creación de tablas e índices.
- Consultas de agregación y agrupación.
- Ranking de géneros y canciones.
- Análisis de popularidad y características musicales.

### 4. Visualización con Power BI

- Diseño de un dashboard de tres páginas.
- Creación de medidas DAX.
- Indicadores y filtros interactivos.
- Gráficos comparativos, de distribución y mapas de calor.

---

## Resultados principales

| Indicador | Resultado |
|---|---:|
| Registros tras la limpieza | 113.549 |
| Géneros musicales | 114 |
| Identificadores de canciones distintos | 89.740 |
| Popularidad media | 33,32 |
| Duración media | 3,80 minutos |

### Algunas observaciones

- Los géneros musicales presentan perfiles diferentes en energía, bailabilidad, valencia y acústica.
- Las canciones explícitas presentan una popularidad media superior en este conjunto de datos.
- Los distintos grupos de popularidad muestran diferencias en la duración media de las canciones.

Estas observaciones describen asociaciones dentro del dataset y no implican relaciones causales.

---

## Estructura del proyecto

```text
spotify-data-analytics/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── results/
│
├── notebooks/
│   └── spotify_analysis.ipynb
│
├── reports/
│   └── screenshots/
│       ├── 01_overview.png
│       ├── 02_audio_features.png
│       └── 03_popularity_genres.png
│
├── sql/
│   ├── 01_create_table.sql
│   └── 02_analysis_queries.sql
│
├── src/
│   ├── __init__.py
│   └── clean_and_analyze.py
│
├── import_spotify.py
├── test_connection.py
├── requirements.txt
├── POWER_BI_GUIDE.md
├── .gitignore
└── README.md
```

---

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd spotify-data-analytics
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Descargar los datos

Descargar el CSV desde la fuente original y guardarlo en:

```text
data/raw/spotify_tracks.csv
```

### 4. Ejecutar la limpieza

```bash
py src/clean_and_analyze.py
```

Este script genera el dataset limpio y los resultados del análisis.

### 5. Ejecutar el análisis exploratorio

Abrir y ejecutar:

```text
notebooks/spotify_analysis.ipynb
```

### 6. Trabajar con PostgreSQL

Crear la base de datos, configurar las credenciales de conexión y ejecutar los scripts SQL de la carpeta `sql/`.

### 7. Abrir el dashboard

Importar el archivo limpio `data/processed/spotify_tracks_clean.csv` en Power BI y seguir las instrucciones de `POWER_BI_GUIDE.md`.

---

## Objetivos de aprendizaje

- Ingeniería y procesamiento de datos.
- Limpieza y transformación de datasets.
- Análisis exploratorio y estadístico.
- Bases de datos relacionales y SQL.
- Visualización y comunicación de resultados.
- Desarrollo de dashboards interactivos.

---

## Autora

**Alejandra Costa**

Proyecto desarrollado como parte de mi portfolio de Ingeniería de Datos.
