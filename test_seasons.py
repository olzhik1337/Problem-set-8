from datetime import date

import pytest

from seasons import minutes_between, minutes_to_words, parse_date


def test_parse_date_valid():
    assert parse_date("2000-01-31") == date(2000, 1, 31)
    assert parse_date("2024-02-29") == date(2024, 2, 29)


def test_parse_date_invalid_format():
    for bad in ["January 1, 2000", "2000/01/01", "01-01-2000", "20000101", "2000-1-1", "cat", ""]:
        with pytest.raises(ValueError):
            parse_date(bad)


def test_parse_date_impossible_date():
    with pytest.raises(ValueError):
        parse_date("2023-02-30")
    with pytest.raises(ValueError):
        parse_date("2023-13-01")


def test_minutes_between_one_year():
    assert minutes_between(date(2023, 1, 1), date(2024, 1, 1)) == 525600


def test_minutes_between_leap_year():
    assert minutes_between(date(2024, 1, 1), date(2025, 1, 1)) == 527040


def test_minutes_between_two_years():
    assert minutes_between(date(2021, 1, 1), date(2023, 1, 1)) == 1051200


def test_minutes_between_same_day():
    assert minutes_between(date(2023, 5, 5), date(2023, 5, 5)) == 0


def test_minutes_between_future():
    with pytest.raises(ValueError):
        minutes_between(date(2030, 1, 1), date(2023, 1, 1))


def test_minutes_to_words():
    assert minutes_to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert minutes_to_words(527040) == "Five hundred twenty-seven thousand forty minutes"
    assert minutes_to_words(1051200) == "One million, fifty-one thousand, two hundred minutes"
    assert minutes_to_words(1052640) == "One million, fifty-two thousand, six hundred forty minutes"
