
-- Esquema PostgreSQL para el dataset limpio de Spotify.

CREATE TABLE IF NOT EXISTS spotify_tracks (
    track_id TEXT,
    artists TEXT,
    album_name TEXT,
    track_name TEXT NOT NULL,
    popularity INTEGER,
    duration_ms BIGINT,
    explicit BOOLEAN,
    danceability NUMERIC(5,4),
    energy NUMERIC(5,4),
    key INTEGER,
    loudness NUMERIC(7,3),
    mode INTEGER,
    speechiness NUMERIC(5,4),
    acousticness NUMERIC(5,4),
    instrumentalness NUMERIC(7,6),
    liveness NUMERIC(5,4),
    valence NUMERIC(5,4),
    tempo NUMERIC(7,3),
    time_signature INTEGER,
    track_genre TEXT NOT NULL,
    duration_min NUMERIC(8,4),
    popularity_group TEXT
);

-- Índices para acelerar consultas.
CREATE INDEX IF NOT EXISTS idx_spotify_genre
ON spotify_tracks(track_genre);

CREATE INDEX IF NOT EXISTS idx_spotify_popularity
ON spotify_tracks(popularity);

CREATE INDEX IF NOT EXISTS idx_spotify_popularity_group
ON spotify_tracks(popularity_group);
