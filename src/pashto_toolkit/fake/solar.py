"""Gregorian to Solar Hijri (the Afghan solar calendar) conversion.

The Afghan year begins on 1 Hamal, at the March equinox, and its months are
those of the Solar Hijri calendar: six of 31 days, five of 30, and Hut with
29, or 30 in a leap year. Leap years follow the astronomical rule, computed
here with the break-year table of the widely used *jalaali* algorithm, which
is exact for Solar Hijri years -61 to 3177.
"""

from datetime import date
from typing import Tuple

_BREAKS = (-61, 9, 38, 199, 426, 686, 756, 818, 1111, 1181, 1210,
           1635, 2060, 2097, 2192, 2262, 2324, 2394, 2456, 3178)


def _div(a: int, b: int) -> int:
    """Integer division truncating toward zero, as the algorithm requires."""
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b > 0) else -q


def _mod(a: int, b: int) -> int:
    return a - _div(a, b) * b


def _year_info(sy: int) -> Tuple[int, int, int]:
    """Return (leap, gregorian year, March day of 1 Hamal) for solar year ``sy``."""
    if not _BREAKS[0] <= sy < _BREAKS[-1]:
        raise ValueError(f"solar year {sy} is outside the supported range")
    gy = sy + 621
    leap_s = -14
    jp = _BREAKS[0]
    jump = 0
    for jm in _BREAKS[1:]:
        jump = jm - jp
        if sy < jm:
            break
        leap_s += _div(jump, 33) * 8 + _div(_mod(jump, 33), 4)
        jp = jm
    n = sy - jp
    leap_s += _div(n, 33) * 8 + _div(_mod(n, 33) + 3, 4)
    if _mod(jump, 33) == 4 and jump - n == 4:
        leap_s += 1
    leap_g = _div(gy, 4) - _div((_div(gy, 100) + 1) * 3, 4) - 150
    march = 20 + leap_s - leap_g
    if jump - n < 6:
        n = n - jump + _div(jump + 4, 33) * 33
    leap = _mod(_mod(n + 1, 33) - 1, 4)
    if leap == -1:
        leap = 4
    return leap, gy, march


def to_solar(day: date) -> Tuple[int, int, int]:
    """``(year, month, day)`` in the Afghan solar calendar for a Gregorian date.

    Month 1 is Hamal and month 12 is Hut.
    """
    sy = day.year - 621
    leap, gy, march = _year_info(sy)
    k = day.toordinal() - date(gy, 3, march).toordinal()
    if k >= 0:
        if k <= 185:
            return sy, 1 + k // 31, k % 31 + 1
        k -= 186
    else:
        # The days before 1 Hamal belong to the previous year. ``leap`` counts
        # years since the last leap year, so 1 means that year was a leap year.
        sy -= 1
        k += 179
        if leap == 1:
            k += 1
    return sy, 7 + k // 30, k % 30 + 1


def is_leap(solar_year: int) -> bool:
    """True when ``solar_year`` has 366 days (Hut has 30)."""
    return _year_info(solar_year)[0] == 0
