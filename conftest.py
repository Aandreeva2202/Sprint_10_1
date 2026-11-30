import pytest
from selenium import webdriver

from data import ADDRESS_FROM, ADDRESS_TO, REQUIREMENT_LAPTOP_TABLE, TARIFF_WORKING
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.route_page import RoutePage
from pages.taxi_order_page import TaxiOrderPage


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def main_page(driver):
    return MainPage(driver)


@pytest.fixture(scope="function")
def route_page(driver):
    return RoutePage(driver)


@pytest.fixture(scope="function")
def taxi_order_page(driver):
    return TaxiOrderPage(driver)


@pytest.fixture(scope="function")
def order_page(driver):
    return OrderPage(driver)


@pytest.fixture(scope="function")
def built_route(main_page, route_page):
    """Предусловие: открыт главный экран и построен маршрут из двух разных адресов."""
    main_page.open_main_page()
    main_page.fill_addresses(ADDRESS_FROM, ADDRESS_TO)
    route_page.wait_for_route_block()


@pytest.fixture(scope="function")
def taxi_form(built_route, route_page, taxi_order_page):
    """Предусловие: открыта форма заказа такси."""
    route_page.click_call_taxi_button()
    taxi_order_page.wait_for_order_form()


@pytest.fixture(scope="function")
def ordered_taxi(taxi_form, taxi_order_page):
    """Предусловие: выбран тариф «Рабочий», включён столик для ноутбука, заказ создан.

    Возвращает стоимость тарифа на момент выбора в виде числа.
    """
    price = taxi_order_page.get_tariff_price(TARIFF_WORKING)
    taxi_order_page.select_tariff(TARIFF_WORKING)
    taxi_order_page.open_requirements_section()
    taxi_order_page.enable_requirement(REQUIREMENT_LAPTOP_TABLE)
    taxi_order_page.click_order_button()
    return price
