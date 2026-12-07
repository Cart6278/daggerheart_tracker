import pytest

import config


@pytest.fixture(autouse=True)
def restore_color_mode():
    """Put GRAYSCALE_MODE and the active colors back after each test."""
    original = config.GRAYSCALE_MODE
    yield
    config.GRAYSCALE_MODE = original
    config.apply_color_mode()


def test_color_mode_uses_color_palette():
    config.GRAYSCALE_MODE = False
    config.apply_color_mode()
    assert config.COLOR_BG == config._COLOR_BG_COLOR
    assert config.COLOR_FEAR_TEXT == config._COLOR_FEAR_TEXT_COLOR
    assert config.COLOR_HOPE_TEXT == config._COLOR_HOPE_TEXT_COLOR
    assert config.COLOR_UI_MUTED == config._COLOR_UI_MUTED_COLOR


def test_grayscale_mode_uses_gray_palette():
    config.GRAYSCALE_MODE = True
    config.apply_color_mode()
    assert config.COLOR_BG == config._COLOR_BG_GRAY
    assert config.COLOR_FEAR_TEXT == config._COLOR_FEAR_TEXT_GRAY
    assert config.COLOR_HOPE_TEXT == config._COLOR_HOPE_TEXT_GRAY
    assert config.COLOR_UI_MUTED == config._COLOR_UI_MUTED_GRAY


def test_switching_back_restores_color_palette():
    config.GRAYSCALE_MODE = True
    config.apply_color_mode()
    config.GRAYSCALE_MODE = False
    config.apply_color_mode()
    assert config.COLOR_BG == config._COLOR_BG_COLOR
