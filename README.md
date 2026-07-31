# urist-tests

Автотесты для сайта-визитки юриста [urist-kasatkin.ru](https://urist-kasatkin.ru), написанные на **Python + Playwright + pytest**.

![Playwright Tests](https://github.com/GredyaginPhilip/urist-tests/actions/workflows/tests.yml/badge.svg)

## О проекте

Набор UI-автотестов для реального лендинга: проверяются работоспособность сайта,
навигация, контактная информация, контент разделов, SEO-теги и адаптивная вёрстка.
Тесты запускаются автоматически при каждом пуше в `main` и ежедневно по расписанию
через GitHub Actions.

## Стек

- [Python 3.14.4](https://www.python.org/)
- [Playwright](https://playwright.dev/python/) — управление браузером
- [pytest](https://docs.pytest.org/) — тест-раннер
- [pytest-base-url](https://github.com/pytest-dev/pytest-base-url) — конфигурация базового URL
- [pytest-html](https://pytest-html.readthedocs.io/) — HTML-отчёты
- GitHub Actions — CI

## Структура проекта

```
urist-tests/
├── .github/workflows/tests.yml   # CI-пайплайн
├── tests/
│   ├── conftest.py               # общие фикстуры (home_page, viewport'ы)
│   ├── test_homepage.py          # smoke-тесты: сайт открывается, базовые элементы
│   ├── test_navigation.py        # переходы по меню, якоря, CTA-кнопки
│   ├── test_content.py           # контакты, услуги, отзывы, SEO, футер
│   └── test_responsive.py        # мобильная / десктопная вёрстка
├── pytest.ini                    # конфигурация pytest и base_url
├── requirements.txt
└── README.md
```

## Что покрыто тестами

| Раздел | Что проверяется |
|---|---|
| Главная страница | title, H1, наличие телефона |
| Навигация | все пункты меню ведут на нужные якоря, CTA-кнопка ведёт в контакты |
| Контакты | телефон, email, кнопка MAX, адрес, режим работы, карта |
| Услуги | все 10 карточек услуг на месте, ключевые услуги видны |
| Отзывы | 3 отзыва, рейтинг 5 звёзд, автор у каждого отзыва |
| SEO | meta description, canonical, alt у логотипа |
| Футер | копирайт |
| Адаптивность | бургер-меню на мобильном, полное меню на десктопе |

## Запуск локально

```bash
# 1. Клонировать репозиторий
git clone https://github.com/GredyaginPhilip/urist-tests.git
cd urist-tests

# 2. Создать виртуальное окружение и установить зависимости
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Установить браузеры Playwright
playwright install

# 4. Запустить все тесты
pytest

# Запустить только smoke-тесты
pytest -m smoke

# Запустить с видимым браузером (headed режим)
pytest --headed

# Сгенерировать HTML-отчёт
pytest --html=report.html --self-contained-html
```

## CI/CD

Тесты автоматически запускаются в GitHub Actions:
- при каждом push и pull request в ветку `main`;
- ежедневно в 06:00 UTC — для контроля регрессии на проде.

HTML-отчёт сохраняется как артефакт сборки и доступен во вкладке Actions.

## Автор

Тесты написаны в рамках практики автоматизированного тестирования с использованием Playwright.
