import allure

from data import ADDRESS_FROM, ROUTE_FREE_COST, ROUTE_POINTS_COUNT, ROUTE_ZERO_DURATION


@allure.title('Тесты на проверку отрисовки маршрута и блока с выбором маршрута')
class TestRouteBuilding:

    @allure.title('На карте отображаются точки начала и конца маршрута')
    def test_map_displays_start_and_end_points(self, built_route, main_page):
        assert main_page.get_route_points_count() == ROUTE_POINTS_COUNT

    @allure.title('Для двух разных адресов под выбором адресов отображается блок с выбором маршрута')
    def test_route_block_displayed_for_different_addresses(self, built_route, route_page):
        assert route_page.is_route_block_displayed()

    @allure.title('Для одинаковых адресов отображается блок с выбором маршрута с текстом «Авто Бесплатно В пути 0 мин.»')
    def test_route_block_shows_free_auto_for_same_addresses(self, main_page, route_page):
        main_page.open_main_page()
        main_page.fill_addresses(ADDRESS_FROM, ADDRESS_FROM)
        assert (route_page.is_route_block_displayed() and
        route_page.get_route_cost() == ROUTE_FREE_COST and
        route_page.get_route_duration() == ROUTE_ZERO_DURATION)
