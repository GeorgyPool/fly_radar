import json
from unittest.mock import patch

import requests

from src.fly_info import Aircraft


def test_attributes():
    """ " Поверка на запись атрибутов класса"""
    result = Aircraft(1, 2, 3, 4)
    assert result.lamin == 1
    assert result.lamax == 2
    assert result.lomin == 3
    assert result.lomax == 4


def test_repr():
    """Проверяет вызов отладочного метода"""
    result = Aircraft(1, 2, 3, 4)
    assert (
        result.__repr__()
        == "Aircraft (url=https://opensky-network.org/api/states/all?, координаты 1 2 3 4)"
    )


def test_bad_coordinate():
    """Проверяет что если не передан хотя-бы один, координат
    возвращает пустой список"""
    result = Aircraft(1, 2, 3)
    assert result.get_api() == []


@patch("requests.get")
def test_correct_get_info_plane(mock_get, list_plane, final_list_plane):
    """Проверка на отдачу списка списков самолетов
    при удачном запросе к API"""
    response_mock = mock_get.return_value
    response_mock.status_code = 200
    response_mock.json.return_value = list_plane
    result = Aircraft(1, 2, 3, 4)
    assert result.get_api() == final_list_plane


@patch("requests.get")
def test_bad_status_code(mock_get):
    """Проверка на возвращение пустого списка
    при, статус коде не равном 200"""
    response_mock = mock_get.return_value
    response_mock.status_code = 404
    result = Aircraft(1, 2, 3, 4)
    assert result.get_api() == []


@patch("requests.get")
def test_error_response(mock_get):
    """При ошибке requests requests.RequestException выдает пустой список"""
    response_mock = mock_get.return_value
    response_mock.side_effect = requests.RequestException
    result = Aircraft(1, 2, 3, 4)
    assert result.get_api() == []


@patch("requests.get")
def test_error_json(mock_get):
    """При ошибке преобразования response в Json json.JSONDecodeError возвращает пустой список"""
    response_mock = mock_get.return_value
    response_mock.status_code = 200
    response_mock.json.side_effect = json.JSONDecodeError("Невалидный JSON", "", 0)
    result = Aircraft(1, 2, 3, 4)
    assert result.get_api() == []


@patch("requests.get")
def test_error_key(mock_get):
    response_mock = mock_get.return_value
    response_mock.status_code = 200
    response_mock.json.return_value = {"bad_key": [[1, 2, 3, 4]]}
    result = Aircraft(1, 2, 3, 4)
    assert result.get_api() == []
