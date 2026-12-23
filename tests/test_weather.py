from weatherapi import describe_weather
import pytest

def test_unknown_weather() -> None:
    assert describe_weather(999)=="unknown"

def test_known_weather() -> None:
    assert describe_weather(3)=="overcast"