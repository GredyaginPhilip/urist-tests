"""
Smoke-тесты главной страницы.

Быстрая проверка, что сайт "жив": открывается, title и заголовок на месте,
телефон присутствует. Такие тесты удобно гонять перед каждым деплоем.
"""

import re
import pytest
from playwright.sync_api import Page, expect

pytestmark = pytest.mark.smoke


def test_homepage_basic_elements(page: Page):
    # 1. Открываем главную страницу сайта
    page.goto("/")

    # 2. Проверяем, что title содержит "Юрист" или "Касаткин" (игнорируя регистр)
    expect(page).to_have_title(re.compile(r"Юрист|Касаткин", re.IGNORECASE))

    # 3. Проверяем, что на странице есть главный заголовок H1 и он видим пользователю
    h1_heading = page.locator("h1").first
    expect(h1_heading).to_be_visible()

    # 4. Проверяем наличие номера телефона
    phone_link = page.locator("a[href^='tel:']").first
    expect(phone_link).to_be_visible()


def test_navigation(page: Page):
    # 1. Открываем главную страницу
    page.goto("/")

    # 2. Находим ссылку с текстом "Услуги"
    services_link = page.locator("text=Услуги").first

    # 3. Кликаем по ссылке
    services_link.click()

    # 4. Проверяем, что URL изменился (переход на якорь #services)
    expect(page).to_have_url(re.compile(r".*#services$"))
