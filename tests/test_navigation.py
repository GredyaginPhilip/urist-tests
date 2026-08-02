"""
Тесты навигации: пункты меню, якоря, кнопки-призывы к действию.
"""

import re
import pytest
from playwright.sync_api import Page, expect

pytestmark = pytest.mark.content


@pytest.mark.parametrize("link_text, anchor", [
    ("Обо мне", "#about"),
    ("Услуги", "#services"),
    ("Преимущества", "#advantages"),
    ("Биография", "#biography"),
    ("Отзывы", "#reviews"),
    ("Контакты", "#contacts"),
])
def test_nav_links_href(home_page: Page, link_text: str, anchor: str):
    """Проверяем, что каждый пункт меню ведёт на нужный якорь (#section)."""
    link = home_page.locator("nav >> text=" + link_text).first
    expect(link).to_have_attribute("href", anchor)


def test_nav_click_scrolls_to_section(home_page: Page):
    """Клик по 'Преимущества' должен перевести на блок с соответствующим id."""
    home_page.locator("nav >> text=Преимущества").first.click()
    expect(home_page).to_have_url(re.compile(r".*#advantages$"))
    expect(home_page.locator("#advantages")).to_be_visible()


def test_hero_cta_leads_to_contacts(home_page: Page):
    """Кнопка 'Получить консультацию' на главном экране ведёт в раздел контактов."""
    # force=True: на кнопке в hero-блоке висит CSS-анимация (пульсация/glow),
    # из-за которой Playwright никогда не считает элемент "стабильным"
    # и штатный click() падает по таймауту. Сам факт клика и переход нас
    # интересуют больше, чем визуальная стабильность элемента.
    home_page.locator("a.btn", has_text="Получить консультацию").click(force=True)
    expect(home_page).to_have_url(re.compile(r".*#contacts$"))