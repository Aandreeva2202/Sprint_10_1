from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 15
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
        self.driver.get(url)

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    def click_to_element(self, locator):
        element = self.wait.until(expected_conditions.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            # во время анимации панели клик перехватывают соседние элементы
            self.driver.execute_script("arguments[0].click();", element)

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    # добавить текст на элемент
    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    # получение текста с элемента
    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    # получение текстов всех элементов, ожидаются непустые тексты
    def get_texts_from_elements(self, locator):
        def texts_are_ready(driver):
            texts = [element.text for element in driver.find_elements(*locator)]
            return texts if texts and all(texts) else False
        return self.wait.until(texts_are_ready)

    def format_locators(self, locator_1, value):
        method, locator = locator_1
        locator = locator.format(value)
        return method, locator

    # ожидание, пока в элементе не появится заданный текст
    def wait_for_text_in_element(self, locator, text, timeout=None):
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        wait.until(expected_conditions.text_to_be_present_in_element(locator, text))

    def wait_for_element_invisible(self, locator):
        self.wait.until(expected_conditions.invisibility_of_element_located(locator))

    # ожидание появления хотя бы одного элемента
    def wait_for_elements_present(self, locator):
        self.wait.until(expected_conditions.presence_of_all_elements_located(locator))

    # получение количества найденных элементов
    def get_elements_count(self, locator):
        return len(self.driver.find_elements(*locator))

    # проверка, что элемент отсутствует
    def is_element_absent(self, locator):
        return not self.driver.find_elements(*locator)

    def is_element_displayed(self, locator):
        return self.find_element_with_wait(locator).is_displayed()
