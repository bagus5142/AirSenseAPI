import pytest
from aqi import kategori


@pytest.mark.parametrize(
    "pm25,expected",
    [
        (10, "baik"),
        (15.5, "baik"),
        (40, "sedang"),
        (100, "tidak sehat"),
        (200, "sangat tidak sehat"),
    ],
)
def test_kategori(pm25, expected):
    assert kategori(pm25) == expected


def test_negatif_ditolak():
    with pytest.raises(ValueError):
        kategori(-1)