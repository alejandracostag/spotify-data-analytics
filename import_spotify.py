
import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Rutas del proyecto
ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "data" / "processed" / "spotify_tracks_clean.csv"

# Configuración de PostgreSQL
USUARIO = "postgres"
HOST = "localhost"
PUERTO = 5433
BASE_DATOS = "spotify_analytics"
CONTRASENA = os.getenv("SPOTIFY_DB_PASSWORD")


def main():
    print("Iniciando importación...")

    if not CSV_PATH.exists():
        raise FileNotFoundError(f"No se encuentra el archivo: {CSV_PATH}")

    if not CONTRASENA:
        raise ValueError(
            "No se ha configurado la variable de entorno SPOTIFY_DB_PASSWORD."
        )

    # Leer el dataset limpio
    df = pd.read_csv(CSV_PATH)

    print("CSV leído correctamente.")
    print("Filas encontradas:", len(df))

    # Crear conexión
    conexion = URL.create(
        drivername="postgresql+psycopg2",
        username=USUARIO,
        password=CONTRASENA,
        host=HOST,
        port=PUERTO,
        database=BASE_DATOS
    )

    engine = create_engine(conexion)

    try:
        print("Conectando con PostgreSQL...")

        # Sustituir los datos conservando la estructura de la tabla.
        with engine.begin() as connection:
            print("Vaciando los datos anteriores...")

            connection.execute(text("DELETE FROM spotify_tracks"))

            print("Importando el dataset limpio...")

            df.to_sql(
                "spotify_tracks",
                connection,
                if_exists="append",
                index=False,
                chunksize=5000
            )

        print("¡Importación terminada correctamente!")
        print("Número de canciones importadas:", len(df))

    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
