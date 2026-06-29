from src.plane import Plane


def recording_plane(plane_list: list) -> list:
    """Принимает список списков, с информацией о самолетах
    и записывает их в атрибуты класса Plane"""
    if not isinstance(plane_list, list) or not plane_list:
        return []

    recording = []
    for p in plane_list:
        try:
            recording.append(Plane(p[1], p[2], p[9], p[7]))
        # fmt: off
        except (IndexError, TypeError):
            # fmt: on
            continue
    return recording
