import pytest

from tip_calculator import calculate_tip, split_bill


def test_calculate_tip_uses_ten_percent_by_default():
    assert calculate_tip(50) == 5.0


def test_calculate_tip_with_custom_percent():
    assert calculate_tip(80, tip_percent=15) == 12.0


def test_split_bill_shares_bill_and_tip_equally():
    assert split_bill(90, people=3) == 33.0


def test_split_bill_rejects_zero_people():
    with pytest.raises(ValueError):
        split_bill(90, people=0)
