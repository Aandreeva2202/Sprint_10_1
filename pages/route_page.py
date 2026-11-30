import allure

from locators.route_page_locators import RoutePageLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions


class RoutePage(BasePage):

    @allure.step('Ждём отображения блока с выбором маршрута')
    def wait_for_route_block(self):
        self.find_element_with_wait(RoutePageLocators.ROUTE_BLOCK)

    @allure.step('Проверяем, что блок с выбором маршрута отображается')
    def is_route_block_displayed(self):
        return self.is_element_displayed(RoutePageLocators.ROUTE_BLOCK)

    @allure.step('Выбираем вид маршрута «{mode_name}»')
    def select_mode(self, mode_name):
        self.click_to_element(self.format_locators(RoutePageLocators.MODE_BY_NAME, mode_name))

    @allure.step('Получаем активный вид маршрута')
    def get_active_mode(self):
        return self.get_text_from_element(RoutePageLocators.ACTIVE_MODE)

    @allure.step('Получаем стоимость маршрута')
    def get_route_cost(self):
        return self.get_text_from_element(RoutePageLocators.ROUTE_COST)

    @allure.step('Получаем время в пути')
    def get_route_duration(self):
        return self.get_text_from_element(RoutePageLocators.ROUTE_DURATION)

    @allure.step('Выбираем тип передвижения «Драйв»')
    def select_drive_type(self):
        self.click_to_element(RoutePageLocators.DRIVE_TYPE)

    @allure.step('Ждём, пока все типы передвижения станут активны, и получаем их количество')
    def get_enabled_transport_types_count(self):
        self.wait.until(expected_conditions.invisibility_of_element_located(RoutePageLocators.DISABLED_TRANSPORT_TYPE))
        return len(self.driver.find_elements(*RoutePageLocators.ENABLED_TRANSPORT_TYPES))

    @allure.step('Нажимаем кнопку «Вызвать такси»')
    def click_call_taxi_button(self):
        self.click_to_element(RoutePageLocators.CALL_TAXI_BUTTON)

    @allure.step('Проверяем, что кнопка «Вызвать такси» активна')
    def is_call_taxi_button_active(self):
        button = self.find_element_with_wait(RoutePageLocators.CALL_TAXI_BUTTON)
        return button.is_displayed() and button.is_enabled()

    @allure.step('Проверяем, что кнопка «Забронировать» активна')
    def is_book_button_active(self):
        button = self.find_element_with_wait(RoutePageLocators.BOOK_BUTTON)
        return button.is_displayed() and button.is_enabled()
