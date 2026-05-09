import pytest
from storagem.utils.preprocessor import sanitize_csv_data


@pytest.fixture
def data_path():
    return "./data/test.csv"


def test_csv_sanitization(data_path):
    assert sanitize_csv_data(data_path)[0] is True
