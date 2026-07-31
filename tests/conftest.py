"""
Общие фикстуры для всех тестов.

base_url берётся из pytest.ini (плагин pytest-base-url),
поэтому в тестах достаточно писать page.goto("/") или
page.goto("/#contacts") — плагин сам подставит домен.
"""

import pytest
from playwright.sync_api import Page


@pytest.fixture
def home_page(page: Page) -> Page:
    """Открывает главную страницу сайта и возвращает объект page."""
    page.goto("/")
    return page


@pytest.fixture
def mobile_viewport(page: Page) -> Page:
    """Устанавливает мобильное разрешение экрана (iPhone X / 375x812)."""
    page.set_viewport_size({"width": 375, "height": 812})
    return page


@pytest.fixture
def desktop_viewport(page: Page) -> Page:
    """Устанавливает десктопное разрешение экрана."""
    page.set_viewport_size({"width": 1440, "height": 900})
    return page
