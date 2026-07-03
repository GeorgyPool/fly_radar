from src.json_saver import JsonSave


def test_counter_obj():
    """Проверяет что добавляет счетчик объектов"""
    JsonSave.counter_obj = 0
    obj_save = JsonSave()
    assert obj_save.counter_obj == 1


def test_empty_list_entry_json():
    """Проверяет что при, передачи пустого списка в метод
    entry_json возвращает пустой список"""
    obj_save = JsonSave()
    result = obj_save.entry_json([], "path")
    assert result == []


def test_positive_recording_to_json(list_classes, tmp_path):
    """Проверяет корректность записи в json файл"""
    path_str = tmp_path / "test_plane.json"
    obj_save = JsonSave()
    result = obj_save.entry_json(list_classes, str(path_str))
    assert result is None
    assert path_str.exists()
    assert path_str.is_file()
    assert path_str.stat().st_size > 0


def test_bad_path_get_plane_json():
    """Проверят что при, отсутствии пути get_plane_json возвращает пустой список"""
    obj_save = JsonSave()
    result = obj_save.get_plane_json("Canada", "polo")
    assert result == []
