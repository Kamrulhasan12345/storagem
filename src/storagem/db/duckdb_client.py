import pathlib
import duckdb
from duckdb import DuckDBPyConnection
from typing import Union

def connect(data_path: Union[str, pathlib.Path]) -> DuckDBPyConnection:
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
    data_file = pathlib.Path(data_path);

    if not data_file.exists():
        raise FileNotFoundError(f"Data file {data_file} does not exist.");

    base_name = data_file.stem;

    db_file = data_file.with_name(f'{base_name}.duckdb');

    return duckdb.connect(database=str(db_file), read_only=True);


