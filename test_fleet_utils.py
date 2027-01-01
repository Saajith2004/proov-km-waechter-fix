# test_fleet_utils.py
import pytest

from fleet_utils import km_to_miles


def test_km_to_miles_converts_the_right_way():
    assert km_to_miles(100) == pytest.approx(62.14, abs=0.01)
