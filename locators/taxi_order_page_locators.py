from selenium.webdriver.common.by import By


class TaxiOrderPageLocators:
    ORDER_FORM = By.XPATH, ".//div[contains(@class, 'tariff-picker') and contains(@class, 'shown')]"

    TARIFF_CARD_BY_NAME = By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='{}']]"
    TARIFF_TITLES = By.XPATH, ".//div[contains(@class, 'tariff-cards')]//div[@class='tcard-title']"
    ACTIVE_TARIFF_TITLES = By.XPATH, ".//div[contains(@class, 'tariff-cards')]//div[contains(@class, 'tcard') and contains(@class, 'active')]//div[@class='tcard-title']"
    TARIFF_PRICE_BY_NAME = By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='{}']]//div[@class='tcard-price']"
    INFO_BUTTON_BY_NAME = By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='{}']]//button[contains(@class, 'tcard-i')]"
    TARIFF_TOOLTIP_BY_NAME = By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='{}']]//div[contains(@class, 'i-floating-tooltip')]"
    TARIFF_TOOLTIP_DESCRIPTION_BY_NAME = By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='{}']]//div[contains(@class, 'i-floating-tooltip')]//div[@class='i-dPrefix']"

    PHONE_FIELD = By.XPATH, ".//div[@class='np-button' and .//div[text()='Телефон']]"
    PAYMENT_FIELD = By.XPATH, ".//div[contains(@class, 'tariff-picker')]//div[contains(@class, 'pp-button')]"
    COMMENT_FIELD = By.XPATH, ".//input[@id='comment']"
    REQUIREMENTS_BLOCK = By.XPATH, ".//div[contains(@class, 'tariff-picker')]//div[contains(concat(' ', normalize-space(@class), ' '), ' reqs ')]"
    REQUIREMENTS_HEADER = By.XPATH, ".//div[contains(@class, 'tariff-picker')]//div[contains(@class, 'reqs-header')]"
    REQUIREMENT_SWITCH = By.XPATH, ".//div[contains(@class, 'r-type-switch') and .//div[text()='{}']]//div[contains(@class, 'switch')]"

    ORDER_BUTTON = By.XPATH, ".//button[contains(concat(' ', normalize-space(@class), ' '), ' smart-button ')]"
    ORDER_BUTTON_TEXT = By.XPATH, ".//span[contains(@class, 'smart-button-main')]"
