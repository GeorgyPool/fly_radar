import pytest

from src.plane import Plane

""" fixture для test_aircraft.py """


@pytest.fixture
def list_plane():
    return {
        "states": [
            [
                "c03517",
                "WJA580  ",
                "Canada",
                1782636013,
                1782636013,
                -73.0207,
                46.5386,
                10668,
                False,
                267.5,
                109.55,
                0.33,
                None,
                10835.64,
                None,
                False,
                0,
            ]
        ]
    }


@pytest.fixture
def final_list_plane():
    return [
        [
            "c03517",
            "WJA580  ",
            "Canada",
            1782636013,
            1782636013,
            -73.0207,
            46.5386,
            10668,
            False,
            267.5,
            109.55,
            0.33,
            None,
            10835.64,
            None,
            False,
            0,
        ]
    ]


"""fixture для test_recording_to_class_plane.py"""


@pytest.fixture
def list_of_list():
    return [
        [
            "c03517",
            "WJA580  ",
            "Canada",
            1782636013,
            1782636013,
            -73.0207,
            46.5386,
            10668,
            False,
            267.5,
            109.55,
            0.33,
            None,
            10835.64,
            None,
            False,
            0,
        ],
        [
            "c07d0b",
            "CGVJE   ",
            "Canada",
            1782646762,
            1782646762,
            -74.3606,
            45.6401,
            76.2,
            False,
            35.68,
            264.21,
            -5.2,
            None,
            83.82,
            None,
            False,
            0,
        ],
    ]


@pytest.fixture
def bad_index():
    return [
        [
            "c03517",
            "WJA580  ",
            "Canada",
        ],
        [
            "c07d0b",
            "CGVJE   ",
            "Canada",
            1782646762,
            1782646762,
            -74.3606,
            45.6401,
            76.2,
            False,
            35.68,
            264.21,
            -5.2,
            None,
            83.82,
            None,
            False,
            0,
        ],
    ]


"""fixture для test_plane_info.py и test_json_saver.py"""


@pytest.fixture
def list_classes():
    plane1 = Plane("MAVERICK", "USA", 150.4, 400)
    plane2 = Plane("Salute", "Canada", 100.0, 300)
    return [plane1, plane2]
