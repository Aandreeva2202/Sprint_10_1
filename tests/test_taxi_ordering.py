import allure

from data import COMPLETED_WINDOW_TITLE_PART, SEARCH_WINDOW_TITLE


@allure.title('Тесты на проверку сценария заказа тарифа Такси')
class TestTaxiOrdering:

    @allure.title('После заказа отображается окно ожидания машины с элементами по ТЗ')
    def test_search_window_elements(self, ordered_taxi, order_page):
        order_page.wait_for_search_window(SEARCH_WINDOW_TITLE)
        assert (order_page.get_order_title() == SEARCH_WINDOW_TITLE and
        order_page.get_timer_text() and
        order_page.is_cancel_button_displayed() and
        order_page.is_details_button_displayed())

    @allure.title('После окончания таймера поиска отображается окно совершенного заказа с элементами по ТЗ')
    def test_completed_order_window_elements(self, ordered_taxi, order_page):
        order_page.wait_for_completed_window(COMPLETED_WINDOW_TITLE_PART)
        assert (COMPLETED_WINDOW_TITLE_PART in order_page.get_order_title() and
        order_page.get_car_number() and
        order_page.is_tariff_image_displayed() and
        order_page.get_driver_name() and
        order_page.is_driver_photo_displayed() and
        order_page.get_driver_rating() and
        order_page.is_cancel_button_displayed() and
        order_page.is_details_button_displayed())

    @allure.title('В окне «Детали» указана стоимость, которая была при выборе тарифа')
    def test_details_show_selected_tariff_cost(self, ordered_taxi, order_page):
        order_page.wait_for_completed_window(COMPLETED_WINDOW_TITLE_PART)
        order_page.click_details_button()
        assert order_page.is_details_displayed() and order_page.is_trip_cost_shown(ordered_taxi)

    @allure.title('Кнопка «Отменить» закрывает окно заказа')
    def test_cancel_button_closes_order_window(self, ordered_taxi, order_page):
        order_page.wait_for_completed_window(COMPLETED_WINDOW_TITLE_PART)
        order_page.click_cancel_button()
        assert order_page.is_order_window_closed()
