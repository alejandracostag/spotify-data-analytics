# Guía para el dashboard de Power BI

Importa `data/processed/spotify_tracks_clean.csv` desde Obtener datos → Texto/CSV.

## Medidas DAX
Ajusta el nombre de la tabla si Power BI no la llama `spotify_tracks_clean`.

```dax
Total Canciones = COUNTROWS(spotify_tracks_clean)

Popularidad Media = AVERAGE(spotify_tracks_clean[popularity])

Duración Media (min) = AVERAGE(spotify_tracks_clean[duration_min])

Energía Media = AVERAGE(spotify_tracks_clean[energy])

Bailabilidad Media = AVERAGE(spotify_tracks_clean[danceability])

Valencia Media = AVERAGE(spotify_tracks_clean[valence])

Canciones Explícitas =
CALCULATE(
    COUNTROWS(spotify_tracks_clean),
    spotify_tracks_clean[explicit] = TRUE()
)
```

## Página 1 — Overview
- Tarjetas: Total Canciones, Popularidad Media, Duración Media, Energía Media.
- Gráfico de barras: popularidad media por género (Top 10).
- Gráfico de dispersión: energía (X) frente a bailabilidad (Y), tamaño por popularidad.
- Segmentadores: género, artista y explicit.

## Página 2 — Audio Features
- Gráfico de barras: energía, bailabilidad, valencia y acousticness por género.
- Dispersión: duración frente a popularidad.
- Matriz de correlación (puedes importar `feature_correlations.csv` como tabla aparte).

## Página 3 — Popularity & Genres
- Ranking de géneros por popularidad media.
- Tabla de canciones más populares.
- Comparación de popularidad media entre explícitas y no explícitas.

## Diseño recomendado
- Fondo casi negro o gris carbón.
- Verde como color de acento inspirado en Spotify.
- Mantén títulos claros y unidades visibles.
- No sobrecargues cada página: 4–6 visualizaciones como máximo.
- Añade un texto breve con 2–3 conclusiones que hayas comprobado con los datos.

## Capturas para GitHub / LinkedIn
Guarda una captura de cada página en `reports/`. No publiques conclusiones ni cifras hasta haberlas obtenido ejecutando el análisis.
