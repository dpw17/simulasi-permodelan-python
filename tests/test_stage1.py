import importlib


def test_app_modules_import():
    modules = [
        "app.theme",
        "app.widgets",
        "app.navigation",
        "app.dashboard",
    ]
    for name in modules:
        assert importlib.import_module(name) is not None


def test_navigation_has_ten_materials():
    from app.navigation import MATERI_TITLES

    assert len(MATERI_TITLES) == 10
