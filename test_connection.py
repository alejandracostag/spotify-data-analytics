
import os

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Configuración de PostgreSQL
USUARIO = "postgres"
HOST = "localhost"
PUERTO = 5433
BASE_DATOS = "spotify_analytics"
CONTRASENA = os.getenv("SPOTIFY_DB_PASSWORD")


def main():
    if not CONTRASENA:
        print("ERROR: No se ha configurado SPOTIFY_DB_PASSWORD.")
        return

    conexion = URL.create(
        "postgresql+psycopg2",
        username=USUARIO,
        password=CONTRASENA,
        host=HOST,
        port=PUERTO,
        database=BASE_DATOS
    )

    engine = create_engine(conexion)

    try:
        with engine.connect() as conn:
            resultado = conn.execute(
                text("SELECT current_database(), current_user")
            )

            print("CONEXIÓN CORRECTA")
            print("Base de datos y usuario:", resultado.fetchone())

    except Exception as error:
        print("ERROR DE CONEXIÓN:")
        print(repr(error))

    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
