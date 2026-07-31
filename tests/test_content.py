"""
Тесты контента: контакты, услуги, отзывы, SEO-метатеги, футер.
"""

import re
import pytest
from playwright.sync_api import Page, expect

pytestmark = pytest.mark.content


# ---------- КОНТАКТЫ ----------

def test_header_phone_number(home_page: Page):
    """В шапке сайта отображается корректный номер телефона."""
    header_phone = home_page.locator("a.header-phone")
    expect(header_phone).to_be_visible()
    expect(header_phone).to_have_attribute("href", "tel:+79508149338")


def test_contacts_section_phone_and_email(home_page: Page):
    """В блоке 'Контакты' есть рабочий телефон и email."""
    contacts = home_page.locator("#contacts")

    phone = contacts.locator("a[href^='tel:']").first
    expect(phone).to_be_visible()
    expect(phone).to_have_attribute("href", "tel:+79508149338")

    email = contacts.locator("a[href^='mailto:']").first
    expect(email).to_be_visible()
    expect(email).to_have_attribute("href", "mailto:kasatkin.kirill@mail.ru")


def test_max_messenger_button(home_page: Page):
    """Кнопка связи через MAX присутствует, кликабельна и открывается в новой вкладке."""
    max_button = home_page.locator("a.btn-max")
    expect(max_button).to_be_visible()
    expect(max_button).to_have_attribute("target", "_blank")
    expect(max_button).to_have_attribute("href", re.compile(r"^https://max\.ru/"))


def test_contacts_address_and_hours(home_page: Page):
    """Проверяем, что указаны адрес кабинета и режим работы."""
    contacts = home_page.locator("#contacts")
    expect(contacts).to_contain_text("Ижевск")
    expect(contacts).to_contain_text("Бородина")
    expect(contacts).to_contain_text("09:00 - 18:00")


def test_map_iframe_present(home_page: Page):
    """На странице контактов встроена карта (Яндекс.Карты)."""
    map_frame = home_page.locator("#contacts iframe")
    expect(map_frame).to_be_visible()
    expect(map_frame).to_have_attribute("src", re.compile(r"yandex\.ru/map-widget"))


# ---------- УСЛУГИ ----------

def test_services_section_has_all_cards(home_page: Page):
    """В разделе 'Мои услуги' отображаются все 10 карточек услуг."""
    cards = home_page.locator("#services .card")
    expect(cards).to_have_count(10)


@pytest.mark.parametrize("service_title", [
    "Семейные споры",
    "Защита прав потребителей",
    "Споры со страховыми компаниями",
    "Споры с застройщиками",
    "Споры с банками",
    "Сделки с недвижимостью",
])
def test_specific_service_visible(home_page: Page, service_title: str):
    """Ключевые услуги присутствуют на странице и видны пользователю."""
    service = home_page.locator("#services h3", has_text=service_title)
    expect(service).to_be_visible()


# ---------- ОТЗЫВЫ ----------

def test_reviews_section_has_three_reviews(home_page: Page):
    """В разделе отзывов отображаются 3 отзыва с 5-звёздочным рейтингом."""
    reviews = home_page.locator("#reviews .card")
    expect(reviews).to_have_count(3)

    stars = home_page.locator("#reviews .review-stars").first
    expect(stars).to_have_text("★★★★★")


def test_reviews_have_author_names(home_page: Page):
    """У каждого отзыва указан автор."""
    authors = home_page.locator("#reviews .review-author")
    expect(authors).to_have_count(3)
    for i in range(authors.count()):
        expect(authors.nth(i)).not_to_be_empty()


# ---------- SEO / META ----------

def test_meta_description_present(home_page: Page):
    """Мета-тег description заполнен и содержит ключевые слова."""
    description = home_page.locator("meta[name='description']")
    expect(description).to_have_attribute(
        "content", re.compile(r"юрист", re.IGNORECASE)
    )


def test_canonical_link_present(home_page: Page):
    """Указана каноническая ссылка на главную страницу."""
    canonical = home_page.locator("link[rel='canonical']")
    expect(canonical).to_have_attribute("href", "https://urist-kasatkin.ru/")


def test_logo_image_visible(home_page: Page):
    """Логотип в шапке сайта отображается корректно."""
    logo = home_page.locator("header img[alt='Логотип']")
    expect(logo).to_be_visible()


# ---------- ФУТЕР ----------

def test_footer_copyright(home_page: Page):
    """В футере указана строка авторских прав."""
    footer = home_page.locator("footer")
    expect(footer).to_contain_text("Все права защищены")
    expect(footer).to_contain_text("Касаткин Кирилл Сергеевич")
