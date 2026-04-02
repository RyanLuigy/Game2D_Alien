import pytest
from src.settings import Settings

@pytest.fixture
def settings():
    return Settings()

@pytest.mark.parametrize("attr, expected", [
    ("screen_width", 1200),
    ("screen_height", 800),
    ("bg_color", (230, 230, 230)),
    ("ship_speed", 1.5),
    ("bullet_speed", 1.0),
    ("bullet_width", 3),
    ("bullet_height", 15),
    ("bullet_color", (60, 60, 60)),
    ("bullet_allowed", 1),
    ("alien_speed", .3),
    ("fleet_drop_speed", 10),
    ("fleet_direction", 1)
])

def test_settings_attributes(settings, attr, expected):
    assert hasattr(settings, attr), f"Settings should have attribute '{attr}'"
    assert getattr(settings, attr) == expected, f"Expected '{attr}' to be {expected}, but got {getattr(settings, attr)}"