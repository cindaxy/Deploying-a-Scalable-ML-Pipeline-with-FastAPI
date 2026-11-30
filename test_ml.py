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


def test_slice_averages(data):
    """Test to see if our mean per categorical slice is in the range 35-50"""
    for salary in data["salary"].unique():
        avg_hours_per_week = data[data["salary"]
                                  == salary]["hours-per-week"].mean()
        assert (
            50 > avg_hours_per_week > 35
        ), f"For {salary}, average of {avg_hours_per_week} not between 35 and 50."
