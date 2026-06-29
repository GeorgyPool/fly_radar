from src.recording_to_class_plane import recording_plane
from src.plane import Plane


def test_correct_recording(list_of_list):
    """Проверяет корректность записи в атрибуты класса Plane,
    возвращает список объектов Plane"""
    result = recording_plane(list_of_list)
    assert isinstance(result, list)
    assert all(isinstance(item, Plane) for item in result)


def test_not_list():
    """Проверка, что при, передачи не списка или пустого списка возвращается
    пустой список"""
    result = recording_plane([])
    assert result == []


def test_error_index(bad_index):
    """Проверят что функция не падает при отсутствии индекса"""
    Plane.counter_plane = 0
    result = recording_plane(bad_index)
    assert len(result) == 1
    assert Plane.counter_plane == 1
