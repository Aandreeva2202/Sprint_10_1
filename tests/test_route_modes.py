import allure

from data import MODE_FAST, MODE_OPTIMAL, MODE_OWN, TRANSPORT_TYPES_COUNT


@allure.title('Тесты на проверку блока с выбором маршрута перед заказом такси')
class TestRouteModes:

    @allure.title('Переключение видов маршрута меняет активный таб и пересчитывает время и стоимость')
    def test_mode_switch_changes_active_tab_and_recalcs(self, built_route, route_page):
        fast_cost = route_page.get_route_cost()
        fast_duration = route_page.get_route_duration()
        route_page.select_mode(MODE_OPTIMAL)
        assert route_page.get_active_mode() == MODE_OPTIMAL
        assert (route_page.get_route_cost(), route_page.get_route_duration()) != (fast_cost, fast_duration)

    @allure.title('В виде маршрута «Свой» становятся активны все типы передвижения')
    def test_own_mode_enables_transport_types(self, built_route, route_page):
        route_page.select_mode(MODE_OWN)
        assert route_page.get_enabled_transport_types_count() == TRANSPORT_TYPES_COUNT

    @allure.title('Для вида маршрута «Быстрый» активна кнопка «Вызвать такси»')
    def test_fast_mode_activates_call_taxi_button(self, built_route, route_page):
        route_page.select_mode(MODE_FAST)
        assert route_page.is_call_taxi_button_active()

    @allure.title('Для вида маршрута «Свой» и типа передвижения «Драйв» активна кнопка «Забронировать»')
    def test_own_drive_mode_activates_book_button(self, built_route, route_page):
        route_page.select_mode(MODE_OWN)
        route_page.select_drive_type()
        assert route_page.is_book_button_active()
