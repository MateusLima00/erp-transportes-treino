"""Conexão com o SQL Server a partir do .env."""
import os
from urllib.parse import quote_plus

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

load_dotenv()


def get_engine(banco: str | None = None) -> Engine:
    """Retorna um engine SQLAlchemy com fast_executemany ligado (carga em lote)."""
    odbc = (
        f"DRIVER={{{os.getenv('DB_DRIVER', 'ODBC Driver 18 for SQL Server')}}};"
        f"SERVER={os.getenv('DB_HOST', 'localhost')},{os.getenv('DB_PORT', '1433')};"
        f"DATABASE={banco or os.getenv('DB_NAME', 'ERP_TREINO')};"
        f"UID={os.getenv('DB_USER', 'sa')};PWD={os.getenv('MSSQL_SA_PASSWORD')};"
        "TrustServerCertificate=yes;"
    )
    return create_engine(
        f"mssql+pyodbc:///?odbc_connect={quote_plus(odbc)}",
        fast_executemany=True,
    )


if __name__ == "__main__":
    from sqlalchemy import text

    with get_engine("master").connect() as conn:
        print(conn.execute(text("SELECT @@VERSION")).scalar())
