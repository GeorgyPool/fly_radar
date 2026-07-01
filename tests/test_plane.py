from src.plane import Plane


def test_correct_record():
    """Проверка записи атрибутов и маг метода __repr__"""
    Plane.counter_plane = 0
    result = Plane("FLY_SKY", "Canada", 10000.0, 150.0)
    assert result.nick_name == "FLY_SKY"
    assert result.country == "Canada"
    assert result.speed == 10000.0
    assert result.height == 150.0
    assert (
        str(result)
        == "Позывной: FLY_SKY, Страна регистрации: Canada, Скорость: 10000.0, Высота: 150.0"
    )
    assert result.counter_plane == 1
