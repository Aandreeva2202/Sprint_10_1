from selenium.webdriver.common.by import By


class RoutePageLocators:
    ROUTE_BLOCK = By.XPATH, ".//div[contains(@class, 'type-picker')]//div[contains(@class, 'modes-container')]"

    MODE_BY_NAME = By.XPATH, ".//div[contains(@class, 'mode') and text()='{}']"
    ACTIVE_MODE = By.XPATH, ".//div[contains(@class, 'modes-container')]/div[contains(@class, 'mode') and contains(@class, 'active')]"

    ROUTE_COST = By.XPATH, ".//div[contains(@class, 'results-text')]/div[@class='text']"
    ROUTE_DURATION = By.XPATH, ".//div[contains(@class, 'results-text')]/div[@class='duration']"

    TRANSPORT_TYPES = By.XPATH, ".//div[contains(@class, 'types-container')]//div[contains(@class, 'type')]"
    DISABLED_TRANSPORT_TYPE = By.XPATH, ".//div[contains(@class, 'types-container')]//div[contains(@class, 'type') and contains(@class, 'disabled')]"
    ENABLED_TRANSPORT_TYPES = By.XPATH, ".//div[contains(@class, 'types-container')]//div[contains(@class, 'type') and not(contains(@class, 'disabled'))]"
    DRIVE_TYPE = By.XPATH, ".//div[contains(@class, 'types-container')]//div[contains(@class, 'type') and contains(@class, 'drive')]"

    CALL_TAXI_BUTTON = By.XPATH, ".//button[@class='button round' and text()='Вызвать такси']"
    BOOK_BUTTON = By.XPATH, ".//button[@class='button round' and text()='Забронировать']"
