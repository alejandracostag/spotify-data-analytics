-- 1. Resumen general del catálogo
SELECT
    COUNT(*) AS total_tracks,
    COUNT(DISTINCT artists) AS distinct_artist_entries,
    COUNT(DISTINCT track_genre) AS total_genres,
    ROUND(AVG(popularity)::numeric, 2) AS avg_popularity,
    ROUND(AVG(duration_min)::numeric, 2) AS avg_duration_min
FROM spotify_tracks;

-- 2. Géneros con mayor popularidad media (mínimo 100 canciones)
SELECT
    track_genre,
    COUNT(*) AS track_count,
    ROUND(AVG(popularity)::numeric, 2) AS avg_popularity
FROM spotify_tracks
GROUP BY track_genre
HAVING COUNT(*) >= 100
ORDER BY avg_popularity DESC
LIMIT 10;

-- 3. Perfil musical medio por género
SELECT
    track_genre,
    ROUND(AVG(danceability)::numeric, 3) AS avg_danceability,
    ROUND(AVG(energy)::numeric, 3) AS avg_energy,
    ROUND(AVG(valence)::numeric, 3) AS avg_valence,
    ROUND(AVG(acousticness)::numeric, 3) AS avg_acousticness
FROM spotify_tracks
GROUP BY track_genre
ORDER BY AVG(popularity) DESC;

-- 4. Canciones más populares
SELECT track_name, artists, track_genre, popularity
FROM spotify_tracks
ORDER BY popularity DESC
LIMIT 20;

-- 5. Comparación explícitas / no explícitas
SELECT
    explicit,
    COUNT(*) AS track_count,
    ROUND(AVG(popularity)::numeric, 2) AS avg_popularity,
    ROUND(AVG(energy)::numeric, 3) AS avg_energy,
    ROUND(AVG(danceability)::numeric, 3) AS avg_danceability
FROM spotify_tracks
GROUP BY explicit
ORDER BY explicit;

-- 6. Relación entre energía y bailabilidad por género
SELECT
    track_genre,
    ROUND(AVG(energy)::numeric, 3) AS avg_energy,
    ROUND(AVG(danceability)::numeric, 3) AS avg_danceability,
    COUNT(*) AS track_count
FROM spotify_tracks
GROUP BY track_genre
ORDER BY avg_energy DESC;

-- 7. Duración media por nivel de popularidad
SELECT
    CASE
        WHEN popularity < 25 THEN '0-24'
        WHEN popularity < 50 THEN '25-49'
        WHEN popularity < 75 THEN '50-74'
        ELSE '75-100'
    END AS popularity_band,
    COUNT(*) AS track_count,
    ROUND(AVG(duration_min)::numeric, 2) AS avg_duration_min
FROM spotify_tracks
GROUP BY popularity_band
ORDER BY MIN(popularity);
