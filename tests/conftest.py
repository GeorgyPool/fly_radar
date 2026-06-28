import pytest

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
