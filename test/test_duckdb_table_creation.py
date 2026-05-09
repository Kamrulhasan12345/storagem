from contextlib import nullcontext
from storagem.db.schema import CreateStoragemTableOptions
from storagem.db.duckdb_client import connect, create_storagem_table
import pytest


@pytest.fixture
def valid_data_path():
    return "./data/test.csv"


@pytest.fixture
def default_test_config():
    return CreateStoragemTableOptions(skipLinesCount=1, replaceIfAlreadyExists=True)


def test_skip_replace_storagem_table_creation(default_test_config, valid_data_path):
    conn = connect(valid_data_path)

    with nullcontext():
        create_storagem_table(
            conn=conn, data_path=valid_data_path, options=default_test_config
        )
