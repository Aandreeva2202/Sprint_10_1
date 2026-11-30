from selenium.webdriver.common.by import By


class OrderPageLocators:
    ORDER_WINDOW = By.XPATH, ".//div[contains(@class, 'order') and contains(@class, 'shown')]"
    ORDER_TITLE = By.XPATH, ".//div[contains(@class, 'order') and contains(@class, 'shown')]//div[contains(@class, 'order-header-title')]"
    ORDER_TIMER = By.XPATH, ".//div[contains(@class, 'order') and contains(@class, 'shown')]//div[contains(@class, 'order-header-time')]"

    CAR_NUMBER = By.XPATH, ".//div[contains(@class, 'order') and contains(@class, 'shown')]//div[contains(@class, 'order-number')]//div[@class='number']"
    TARIFF_IMAGE = By.XPATH, ".//div[contains(@class, 'order') and contains(@class, 'shown')]//div[contains(@class, 'order-number')]//img"

    DRIVER_RATING = By.XPATH, ".//div[contains(@class, 'order') and contains(@class, 'shown')]//div[contains(@class, 'order-btn-rating')]"
    DRIVER_PHOTO = By.XPATH, ".//div[contains(@class, 'order-btn-rating')]/ancestor::div[contains(@class, 'order-button')]//img"
    DRIVER_NAME = By.XPATH, ".//div[contains(@class, 'order-btn-rating')]/ancestor::div[contains(@class, 'order-button')]/following-sibling::div"

    CANCEL_BUTTON = By.XPATH, ".//div[contains(@class, 'order-btn-group') and .//div[text()='Отменить']]//button"
    DETAILS_BUTTON = By.XPATH, ".//div[contains(@class, 'order-btn-group') and .//div[text()='Детали']]//button"

    DETAILS_PANEL = By.XPATH, ".//div[contains(@class, 'order') and contains(@class, 'shown')]//div[contains(concat(' ', normalize-space(@class), ' '), ' order-details ')]"
    TRIP_COST_BY_PRICE = By.XPATH, ".//div[contains(@class, 'order-details-row') and .//div[text()='Еще про поездку']]//div[contains(@class, 'o-d-sh') and contains(., '{}')]"
