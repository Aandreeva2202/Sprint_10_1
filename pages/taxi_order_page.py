import allure

from locators.taxi_order_page_locators import TaxiOrderPageLocators
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):

    @allure.step('Ждём открытия формы заказа')
    def wait_for_order_form(self):
        self.find_element_with_wait(TaxiOrderPageLocators.ORDER_FORM)

    @allure.step('Получаем названия всех тарифов')
    def get_tariff_names(self):
        return self.get_texts_from_elements(TaxiOrderPageLocators.TARIFF_TITLES)

    @allure.step('Получаем названия активных тарифов')
    def get_active_tariff_names(self):
        return self.get_texts_from_elements(TaxiOrderPageLocators.ACTIVE_TARIFF_TITLES)

    @allure.step('Выбираем тариф «{name}»')
    def select_tariff(self, name):
        self.click_to_element(self.format_locators(TaxiOrderPageLocators.TARIFF_CARD_BY_NAME, name))

    @allure.step('Получаем стоимость тарифа «{name}»')
    def get_tariff_price(self, name):
        return int(self.get_text_from_element(self.format_locators(TaxiOrderPageLocators.TARIFF_PRICE_BY_NAME, name)).replace(' ₽', ''))

    @allure.step('Наводим курсор на иконку i тарифа «{name}»')
    def hover_tariff_info_button(self, name):
        button = self.find_element_with_wait(self.format_locators(TaxiOrderPageLocators.INFO_BUTTON_BY_NAME, name))
        self.execute_script(
            "arguments[0].dispatchEvent(new MouseEvent('mouseover', {bubbles: true}));"
            "arguments[0].dispatchEvent(new MouseEvent('mouseenter', {bubbles: true}));"
            "arguments[0].dispatchEvent(new MouseEvent('mousemove', {bubbles: true}));",
            button)

    @allure.step('Проверяем, что у тарифа «{name}» отображается всплывающее окно с описанием')
    def is_tariff_tooltip_displayed(self, name):
        return self.is_element_displayed(self.format_locators(TaxiOrderPageLocators.TARIFF_TOOLTIP_BY_NAME, name))

    @allure.step('Получаем описание тарифа «{name}» из всплывающего окна')
    def get_tariff_description(self, name):
        return self.get_text_from_element(self.format_locators(TaxiOrderPageLocators.TARIFF_TOOLTIP_DESCRIPTION_BY_NAME, name))

    @allure.step('Проверяем, что поле «Телефон» отображается')
    def is_phone_field_displayed(self):
        return self.is_element_displayed(TaxiOrderPageLocators.PHONE_FIELD)

    @allure.step('Проверяем, что поле «Способ оплаты» отображается')
    def is_payment_field_displayed(self):
        return self.is_element_displayed(TaxiOrderPageLocators.PAYMENT_FIELD)

    @allure.step('Проверяем, что поле «Комментарий водителю» отображается')
    def is_comment_field_displayed(self):
        return self.is_element_displayed(TaxiOrderPageLocators.COMMENT_FIELD)

    @allure.step('Проверяем, что блок «Требования к заказу» отображается')
    def is_requirements_block_displayed(self):
        return self.is_element_displayed(TaxiOrderPageLocators.REQUIREMENTS_BLOCK)

    @allure.step('Получаем текст кнопки заказа')
    def get_order_button_text(self):
        return self.get_text_from_element(TaxiOrderPageLocators.ORDER_BUTTON_TEXT)

    @allure.step('Разворачиваем блок «Требования к заказу»')
    def open_requirements_section(self):
        self.click_to_element(TaxiOrderPageLocators.REQUIREMENTS_HEADER)

    @allure.step('Включаем требование «{name}»')
    def enable_requirement(self, name):
        self.click_to_element(self.format_locators(TaxiOrderPageLocators.REQUIREMENT_SWITCH, name))

    @allure.step('Нажимаем кнопку заказа')
    def click_order_button(self):
        self.click_to_element(TaxiOrderPageLocators.ORDER_BUTTON)
