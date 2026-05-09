from storagem.db.duckdb_client import connect
import pytest
import pathlib


@pytest.fixture
def valid_data_path():
    return "./data/test.csv"


@pytest.fixture
def invalid_data_path():
    return "./data/invalid.csv"


def test_valid_duckdb_connect(valid_data_path):
    connect(valid_data_path)


def test_invalid_duckdb_connect(invalid_data_path):
    p = pathlib.Path(invalid_data_path)

    with pytest.raises(FileNotFoundError) as excinfo:
        connect(invalid_data_path)

    assert str(excinfo.value) == f"Data file {p} does not exist."
