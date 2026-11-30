import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from urls import URL_MAIN_PAGE
from selenium.webdriver.support import expected_conditions


class MainPage(BasePage):

    @allure.step('Открываем главную страницу')
    def open_main_page(self):
        self.go_to_url(URL_MAIN_PAGE)
        self.find_element_with_wait(MainPageLocators.FROM_INPUT)

    @allure.step('Вводим адреса в поля «Откуда» и «Куда»')
    def fill_addresses(self, from_address, to_address):
        self.add_text_to_element(MainPageLocators.FROM_INPUT, from_address)
        self.add_text_to_element(MainPageLocators.TO_INPUT, to_address)

    @allure.step('Ждём отрисовки маршрута и получаем количество точек на карте')
    def get_route_points_count(self):
        self.wait.until(expected_conditions.presence_of_all_elements_located(MainPageLocators.ROUTE_POINT))
        return len(self.driver.find_elements(*MainPageLocators.ROUTE_POINT))
