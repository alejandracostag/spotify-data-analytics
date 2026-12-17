from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "spotify_tracks.csv"
OUT_DIR = ROOT / "data" / "processed"
RESULTS_DIR = ROOT / "data" / "results"

NUMERIC_FEATURES = [
    "popularity", "duration_ms", "danceability", "energy", "loudness",
    "speechiness", "acousticness", "instrumentalness", "liveness",
    "valence", "tempo"
]

def main():
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"No encuentro {RAW_FILE}. Descarga el CSV y guárdalo en data/raw/spotify_tracks.csv"
        )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(RAW_FILE)
    df.columns = [c.strip().lower() for c in df.columns]

    # Algunos CSV incluyen una columna índice exportada.
    df = df.drop(columns=[c for c in df.columns if c.startswith("unnamed:")], errors="ignore")

    required = ["track_name", "artists", "popularity", "track_genre"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Faltan columnas necesarias: {missing}. Columnas encontradas: {list(df.columns)}")

    initial_rows = len(df)
    df = df.drop_duplicates()
    df = df.dropna(subset=required).copy()

    for col in NUMERIC_FEATURES:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convertir duración de milisegundos a minutos.
    if "duration_ms" in df.columns:
        df["duration_min"] = df["duration_ms"] / 60000


    # Validaciones de rango para características normalizadas.
    bounded_features = [
        "danceability", "energy", "speechiness", "acousticness",
        "instrumentalness", "liveness", "valence"
    ]
    for col in bounded_features:
        if col in df.columns:
            df.loc[~df[col].between(0, 1), col] = pd.NA

    if "popularity" in df.columns:
        df.loc[~df["popularity"].between(0, 100), "popularity"] = pd.NA

    df = df.dropna(subset=["popularity", "track_genre"])

	#Clasificar las canciones según su popularidad.
    df["popularity_group"] = pd.cut(
        df["popularity"],
        bins=[-1, 39, 69, 100],
        labels=["Low", "Medium", "High"]
    )

    genre_cols = [c for c in [
        "popularity", "danceability", "energy", "valence", "acousticness",
        "instrumentalness", "tempo", "duration_min"
    ] if c in df.columns]

    genre_summary = (
        df.groupby("track_genre")
          .agg(
              **{col: (col, "mean") for col in genre_cols},
              track_count=("track_name", "count")
          )
          .reset_index()
          .sort_values("popularity", ascending=False)
    )

    corr_cols = [c for c in NUMERIC_FEATURES if c in df.columns]
    correlations = df[corr_cols].corr(numeric_only=True)

    df.to_csv(OUT_DIR / "spotify_tracks_clean.csv", index=False)
    genre_summary.to_csv(RESULTS_DIR / "genre_summary.csv", index=False)
    correlations.to_csv(RESULTS_DIR / "feature_correlations.csv")

    print(f"Filas originales: {initial_rows:,}")
    print(f"Filas limpias: {len(df):,}")
    print(f"Filas eliminadas: {initial_rows - len(df):,}")
    print(f"Géneros: {df['track_genre'].nunique():,}")
    print(f"Dataset limpio guardado en: {OUT_DIR}")
    print(f"Resultados guardados en: {RESULTS_DIR}")

if __name__ == "__main__":
    main()
