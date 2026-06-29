from src.plane import PlaneInfo


def test_empty_list():
    info_plane = PlaneInfo([])
    result_speed = info_plane.sort_by_speed()
    result_height = info_plane.sorted_by_height()
    result_str = info_plane.get_info()
    assert result_speed == []
    assert result_height == []
    assert result_str == ""


def test_get_info_correct(list_classes):
    """Проверяет корректность вывода информации
    из полученного списка классов"""
    info_plane = PlaneInfo(list_classes)
    result = info_plane.get_info()
    assert (
        result
        == "Позывной: MAVERICK, Страна регистрации: USA, Скорость: 150.4, Высота: 400\nПозывной: "
        "Salute, Страна регистрации: Canada, Скорость: 100.0, Высота: 300\n"
    )


def test_sort_by_speed(list_classes):
    """Проверяет корректность сортировки"""
    info_plane = PlaneInfo(list_classes)
    result = info_plane.sort_by_speed()
    assert result[0].speed == 150.4
    assert result[1].speed == 100.0


def test_sorted_by_set_speed(list_classes):
    """Проверяет корректность сортировки при установленном лимите"""
    info_plane = PlaneInfo(list_classes)
    result = info_plane.sort_by_speed(130)
    assert len(result) == 1
    assert result[0].speed == 150.4


def test_sort_by_height(list_classes):
    """Проверяет корректность сортировки по высоте"""
    info_plane = PlaneInfo(list_classes)
    result = info_plane.sorted_by_height()
    assert result[0].height == 400
    assert result[1].height == 300


def test_sort_by_set_height(list_classes):
    """Проверяет сортировку при установленном лимитом высоты"""
    info_plane = PlaneInfo(list_classes)
    result = info_plane.sorted_by_height(350)
    assert len(result) == 1
    assert result[0].height == 400
