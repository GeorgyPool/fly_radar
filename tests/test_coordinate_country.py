import json
from unittest.mock import patch

import requests

from src.fly_info import CoordinateCountry


def test_repr():
    """Проверяет вывод отладочного метода"""
    result = CoordinateCountry("Canada")
    assert (
        result.__repr__()
        == "CoordinateCountry (url=https://nominatim.openstreetmap.org/search headers={'User-Agent': 'test-app/1.0'} "
        "params={'country': 'Canada', 'format': 'json', 'limit': 1})"
    )


@patch("requests.get")
def test_correct_get(mock_get):
    """Проверяет что класс отдает список при удачном
    обращении к API"""
    mock_response = mock_get.return_value
    mock_response.status_code = 200
    mock_response.json.return_value = [{"boundingbox": [1, 2, 5, 7]}]
    result = CoordinateCountry("Canada")
    assert result.get_api() == [1, 2, 5, 7]


@patch("requests.get")
def test_dont_correct_status_code(mock_get):
    """Проверяет что при, статус коде не равном 200
    возвращает пустой список"""
    response_mock = mock_get.return_value
    response_mock.status_code = 404
    result = CoordinateCountry("Canada")
    assert result.get_api() == []


@patch("requests.get")
def test_error_response(mock_get):
    """Проверка работы класса на возникновении ошибки requests.RequestException
    в переменной response возвращает пустой список"""
    mock_get.side_effect = requests.RequestException
    result = CoordinateCountry("Canada").get_api()
    assert result == []


@patch("requests.get")
def test_error_json(mock_get):
    """Проверка при возникновении ошибки json.JSONDecodeError
    возвращает пустой список"""
    response_mock = mock_get.return_value
    response_mock.status_code = 200
    response_mock.json.side_effect = json.JSONDecodeError("Невалидный JSON", "", 0)
    result = CoordinateCountry("Canada").get_api()
    assert result == []


@patch("requests.get")
def test_key_not_find(mock_get):
    """Проверяет что при отсутствии ключа возвращает пустой список"""
    response_mock = mock_get.return_value
    response_mock.status_code = 200
    response_mock.json.return_value = [{"height": [1, 2, 5, 7]}]
    result = CoordinateCountry("Canada")
    assert result.get_api() == []
