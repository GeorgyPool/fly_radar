from src.fly_info import Aircraft, CoordinateCountry


def get_coordinate_aeroplanes(str_country):
    """Принимает название странны и возвращает список
    самолетов по указанным координатам странны"""
    get_cord = CoordinateCountry(str_country)
    get_plane = Aircraft(*get_cord.get_api())
    return get_plane.get_api()
