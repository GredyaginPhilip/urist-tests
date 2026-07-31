"""
Тесты адаптивной вёрстки: мобильное и десктопное меню.
"""

import pytest
from playwright.sync_api import Page, expect

pytestmark = pytest.mark.responsive


def test_mobile_burger_menu_visible(page: Page, mobile_viewport: Page):
    """На мобильном разрешении должна отображаться кнопка гамбургер-меню."""
    page.goto("/")
    burger = page.locator(".burger")
    expect(burger).to_be_visible()


def test_desktop_nav_visible_without_burger_click(page: Page, desktop_viewport: Page):
    """На десктопном разрешении меню сразу видно, без клика по гамбургеру."""
    page.goto("/")
    nav_links = page.locator("nav .nav-links")
    expect(nav_links).to_be_visible()
