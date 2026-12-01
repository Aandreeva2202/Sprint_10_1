import allure
import pytest

from data import (
    ORDER_BUTTON_TEXT,
    TARIFF_COMFORTING,
    TARIFF_DESCRIPTIONS,
    TARIFF_GLAMOROUS,
    TARIFF_SLEEPY,
    TARIFF_TALKATIVE,
    TARIFF_VACATION,
    TARIFF_WORKING,
    TAXI_TARIFFS,
)


@allure.title('Тесты на проверку формы заказа тарифа Такси')
class TestTaxiOrderForm:

    @allure.title('В форме заказа отображаются все 6 тарифов по ТЗ, один из них активный')
    def test_order_form_shows_all_tariffs_with_one_active(self, taxi_form, taxi_order_page):
        assert taxi_order_page.get_tariff_names() == TAXI_TARIFFS and taxi_order_page.get_active_tariff_names() == [TARIFF_WORKING]

    @allure.title('При наведении на иконку i тарифа отображается всплывающее окно с описанием по ТЗ')
    @pytest.mark.parametrize(
        'tariff_name',
        [
            TARIFF_WORKING,
            pytest.param(
                TARIFF_SLEEPY,
                marks=pytest.mark.xfail(reason='Баг: в описании тарифа «Сонный» показано описание тарифа «Разговорчивый»'),
            ),
            TARIFF_VACATION,
            pytest.param(
                TARIFF_TALKATIVE,
                marks=pytest.mark.xfail(reason='Баг: в описании тарифа «Разговорчивый» показано описание тарифа «Сонный»'),
            ),
            TARIFF_COMFORTING,
            TARIFF_GLAMOROUS,
        ],
    )
    def test_tariff_tooltip_shows_requirements_description(self, taxi_form, taxi_order_page, tariff_name):
        taxi_order_page.select_tariff(tariff_name)
        taxi_order_page.hover_tariff_info_button(tariff_name)
        assert (taxi_order_page.is_tariff_tooltip_displayed(tariff_name) and
                taxi_order_page.get_tariff_description(tariff_name) == TARIFF_DESCRIPTIONS[tariff_name])

    @allure.title('Под тарифами отображаются поля Телефон, Способ оплаты, Комментарий водителю, Требования к заказу и кнопка заказа')
    def test_order_form_displays_order_fields(self, taxi_form, taxi_order_page): 
        assert taxi_order_page.is_phone_field_displayed() and taxi_order_page.is_payment_field_displayed() and taxi_order_page.is_comment_field_displayed() and taxi_order_page.is_requirements_block_displayed() and taxi_order_page.get_order_button_text() == ORDER_BUTTON_TEXT
