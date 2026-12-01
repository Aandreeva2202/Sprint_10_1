# предустановленные адреса
ADDRESS_FROM = 'Хамовнический вал, 34'
ADDRESS_TO = 'Зубовский бульвар, 37'

# виды маршрута
MODE_OPTIMAL = 'Оптимальный'
MODE_FAST = 'Быстрый'
MODE_OWN = 'Свой'

# типы передвижения: Машина, Пешком, Такси, Велосипед, Самокат, Драйв
TRANSPORT_TYPES_COUNT = 6

# тарифы Такси
TARIFF_WORKING = 'Рабочий'
TARIFF_SLEEPY = 'Сонный'
TARIFF_VACATION = 'Отпускной'
TARIFF_TALKATIVE = 'Разговорчивый'
TARIFF_COMFORTING = 'Утешительный'
TARIFF_GLAMOROUS = 'Глянцевый'

TAXI_TARIFFS = [
    TARIFF_WORKING,
    TARIFF_SLEEPY,
    TARIFF_VACATION,
    TARIFF_TALKATIVE,
    TARIFF_COMFORTING,
    TARIFF_GLAMOROUS,
]

TARIFF_DESCRIPTIONS = {
    TARIFF_WORKING: 'Для деловых особ, которых отвлекают',
    TARIFF_SLEEPY: 'Для тех, кто не выспался',
    TARIFF_VACATION: 'Если пришла пора отдохнуть',
    TARIFF_TALKATIVE: 'Если мысли не выходят из головы',
    TARIFF_COMFORTING: 'Если хочется свернуться калачиком',
    TARIFF_GLAMOROUS: 'Если нужно блистать',
}

REQUIREMENT_LAPTOP_TABLE = 'Столик для ноутбука'

ORDER_BUTTON_TEXT = 'Ввести номер и заказать'

# тексты блока с выбором маршрута
ROUTE_FREE_COST = 'Авто Бесплатно'
ROUTE_ZERO_DURATION = 'В пути 0 мин.'
ROUTE_POINTS_COUNT = 2

# тексты окна заказа
SEARCH_WINDOW_TITLE = 'Поиск машины'
COMPLETED_WINDOW_TITLE_PART = 'мин. и приедет'
