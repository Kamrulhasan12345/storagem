from storagem.utils.constants import REQUIRED_COLUMNS, DUCKDB_COLUMN_MAPPING
from storagem.db.schema import CreateStoragemTableOptions
import pathlib
import duckdb
from duckdb import DuckDBPyConnection
from typing import Union


def connect(
    data_path: Union[str, pathlib.Path], read_only: bool = False
) -> DuckDBPyConnection:
    """
    Initialize a DuckDB database connection based on the data path

    Parameters
    data_path: str | pathlib.Path
        The path to the data file.

    Returns
    DuckDBPyConnection
        A connection to the DuckDB database.


    The function will look for a DuckDB database file with the same name but with a .duckdb extension in the same directory.
    """
    data_file = pathlib.Path(data_path)

    if not data_file.exists():
        raise FileNotFoundError(f"Data file {data_file} does not exist.")

    base_name = data_file.stem
    db_file = data_file.with_name(f"{base_name}.duckdb")
    return duckdb.connect(database=str(db_file), read_only=read_only)


def create_storagem_table(
    conn: DuckDBPyConnection,
    data_path: Union[str, pathlib.Path],
    options: CreateStoragemTableOptions,
) -> None:
    """
    Populate the DuckDB database with the data from the CSV file.

    Parameters
    conn: DuckDBPyConnection
        The connection to the DuckDB database.
    data_path: str | pathlib.Path
        The path to the data file.

    The function will create a table named 'storagem_data' and insert the data from the CSV file into it.
    """
    data_file = pathlib.Path(data_path)
    if not data_file.exists():
        raise FileNotFoundError(f"Data file {data_file} does not exist.")

    csv_columns_sql = ", ".join(
        f"{name}: {dtype}" for name, dtype in REQUIRED_COLUMNS.items()
    )

    table_columns_sql = ", ".join(
        f"CAST({name} AS {REQUIRED_COLUMNS[name]}) AS {new_name}"
        for name, new_name in DUCKDB_COLUMN_MAPPING.items()
    )[:-1]

    if options.replaceIfAlreadyExists:
        query = "DROP TABLE IF EXISTS storagem_data;"
        conn.execute(query=query)

    query = f"""
    CREATE TABLE IF NOT EXISTS storagem_data AS
    SELECT 
        {table_columns_sql},
        ({DUCKDB_COLUMN_MAPPING['"File Name"']} LIKE '%\\') AS is_folder
    FROM read_csv(
        '{data_file}',
        -- columns = {{{csv_columns_sql}}},
        header = true,
        delim = ',',
        escape = '',
        null_padding = true,
        skip = {options.skipLinesCount}
    );
    CREATE UNIQUE INDEX idx_mft ON storagem_data({DUCKDB_COLUMN_MAPPING["MFTRECNO"]});
    """

    conn.execute(query=query)
