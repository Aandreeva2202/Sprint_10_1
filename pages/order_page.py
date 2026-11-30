import allure

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Ждём окно ожидания машины')
    def wait_for_search_window(self, title):
        self.find_element_with_wait(OrderPageLocators.ORDER_WINDOW)
        self.wait_for_text_in_element(OrderPageLocators.ORDER_TITLE, title)

    @allure.step('Ждём окно совершенного заказа')
    def wait_for_completed_window(self, title_part):
        self.wait_for_text_in_element(OrderPageLocators.ORDER_TITLE, title_part, timeout=60)

    @allure.step('Получаем заголовок окна заказа')
    def get_order_title(self):
        return self.get_text_from_element(OrderPageLocators.ORDER_TITLE)

    @allure.step('Получаем показание таймера')
    def get_timer_text(self):
        return self.get_text_from_element(OrderPageLocators.ORDER_TIMER)

    @allure.step('Получаем номер автомобиля')
    def get_car_number(self):
        return self.get_text_from_element(OrderPageLocators.CAR_NUMBER)

    @allure.step('Проверяем, что картинка тарифа отображается')
    def is_tariff_image_displayed(self):
        return self.is_element_displayed(OrderPageLocators.TARIFF_IMAGE)

    @allure.step('Получаем имя водителя')
    def get_driver_name(self):
        return self.get_text_from_element(OrderPageLocators.DRIVER_NAME)

    @allure.step('Проверяем, что фото водителя отображается')
    def is_driver_photo_displayed(self):
        return self.is_element_displayed(OrderPageLocators.DRIVER_PHOTO)

    @allure.step('Получаем рейтинг водителя')
    def get_driver_rating(self):
        return self.get_text_from_element(OrderPageLocators.DRIVER_RATING)

    @allure.step('Нажимаем кнопку «Отменить»')
    def click_cancel_button(self):
        self.click_to_element(OrderPageLocators.CANCEL_BUTTON)

    @allure.step('Проверяем, что кнопка «Отменить» отображается')
    def is_cancel_button_displayed(self):
        return self.is_element_displayed(OrderPageLocators.CANCEL_BUTTON)

    @allure.step('Нажимаем кнопку «Детали»')
    def click_details_button(self):
        self.click_to_element(OrderPageLocators.DETAILS_BUTTON)

    @allure.step('Проверяем, что кнопка «Детали» отображается')
    def is_details_button_displayed(self):
        return self.is_element_displayed(OrderPageLocators.DETAILS_BUTTON)

    @allure.step('Проверяем, что блок «Детали» отображается')
    def is_details_displayed(self):
        return self.is_element_displayed(OrderPageLocators.DETAILS_PANEL)

    @allure.step('Проверяем, что в блоке «Еще про поездку» указана стоимость «{price}»')
    def is_trip_cost_shown(self, price):
        return self.is_element_displayed(self.format_locators(OrderPageLocators.TRIP_COST_BY_PRICE, price))

    @allure.step('Проверяем, что окно заказа закрылось')
    def is_order_window_closed(self):
        self.wait_for_element_invisible(OrderPageLocators.ORDER_WINDOW)
        return not self.driver.find_elements(*OrderPageLocators.ORDER_WINDOW)
