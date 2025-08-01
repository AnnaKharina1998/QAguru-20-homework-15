import pytest
import allure
from selene import browser, have


# 1. Пропустите мобильный тест, если соотношение сторон десктопное (и наоборот)
def test_desktop_sing_up_skip(setup_browser):
    if setup_browser == 'Mobile':
        pytest.skip(reason='Запуск десктопных тестов')

    browser.open('https://github.com/')
    browser.element('.HeaderMenu-link--sign-up').click()
    browser.element("h1").should(have.text("Create your free account"))


def test_mobile_sign_up_skip(setup_browser):
    if setup_browser == 'Desktop':
        pytest.skip(reason='Запуск мобильных тестов')

    browser.open('https://github.com/')
    browser.element('.Button-label').click()
    browser.element('.HeaderMenu-link--sign-up').click()
    browser.element("h2").should(have.text("Sign up to GitHub"))


# Переопределите параметр с помощью indirect

@pytest.mark.parametrize('desktop_browser', [(1920, 1080)], indirect=True, ids=['FullHD'])
def test_desktop_sing_up_reparam(desktop_browser):
    browser.open('https://github.com/')
    browser.element('.HeaderMenu-link--sign-up').click()
    browser.element("h1").should(have.text("Create your free account"))


@pytest.mark.parametrize('mobile_browser', [(360, 800)], indirect=True, ids=['IphoneProMaxUltra'])
def test_mobile_sing_up_reparam(mobile_browser):
    browser.open('https://github.com/')
    browser.element('.Button-label').click()
    browser.element('.HeaderMenu-link--sign-up').click()
    browser.element("h2").should(have.text("Sign up to GitHub"))


# 3. Сделайте разные фикстуры для каждого теста..

def test_desktop_sing_up_own_fixture(desktop_browser):
    browser.open('https://github.com/')
    browser.element('.HeaderMenu-link--sign-up').click()
    browser.element("h1").should(have.text("Create your free account"))


def test_mobile_sing_up_own_fixture(mobile_browser):
    browser.open('https://github.com/')
    browser.element('.Button-label').click()
    browser.element('.HeaderMenu-link--sign-up').click()
    browser.element("h2").should(have.text("Sign up to GitHub"))
