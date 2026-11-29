import pytest
import pandas as pd

@pytest.fixture
def data():
    """Loads Census Data"""
    df = pd.read_csv("data/census.csv")
    return df

def test_no_empty_cells(data):
    """Checks that the census data has no empty cells."""
    empty_cells = data.isna().sum().sum()
    assert empty_cells == 0, f"Data has {empty_cells} empty cells."

def test_age_range(data):
    """Checks that the census age is between 16-120"""
    min_age = data["age"].min()
    max_age = data["age"].max()
    assert min_age > 16, f"Youngest age {min_age} is out of range."
    assert max_age < 120, f"Oldest age {max_age} is out of range."
