import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from urls import URL_MAIN_PAGE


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
        self.wait_for_elements_present(MainPageLocators.ROUTE_POINT)
        return self.get_elements_count(MainPageLocators.ROUTE_POINT)
