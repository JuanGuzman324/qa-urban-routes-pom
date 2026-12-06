from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

import helpers


class UrbanRoutesPage:
    # Direcciones
    FROM_FIELD = (By.ID, 'from')
    TO_FIELD = (By.ID, 'to')

    # Tarifas
    CALL_TAXI_BUTTON = (By.XPATH, '//button[contains(text(), "Pedir un taxi")]')
    COMFORT_TARIFF_CARD = (By.XPATH, '//div[contains(text(), "Comfort")]')
    ACTIVE_TARIFF_TITLE = (By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-title"]')

    # Número de teléfono
    PHONE_NUMBER_BUTTON = (By.XPATH, '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')
    PHONE_INPUT = (By.ID, 'phone')
    PHONE_NEXT_BUTTON = (By.CSS_SELECTOR, '.full')
    SMS_CODE_INPUT = (By.ID, 'code')
    PHONE_CONFIRM_BUTTON = (By.XPATH, '//button[contains(text(), "Confirmar")]')
    SAVED_PHONE_NUMBER = (By.CLASS_NAME, 'np-text')

    # Método de pago
    PAYMENT_METHOD_BUTTON = (By.XPATH, '//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]')
    ADD_CARD_BUTTON = (By.XPATH, '//div[contains(text(), "Agregar tarjeta")]')
    CARD_NUMBER_INPUT = (By.ID, 'number')
    CARD_CODE_INPUT = (By.XPATH, '//input[@class="card-input" and @id="code"]')
    CARD_CONFIRM_BUTTON = (By.XPATH, '//button[contains(text(), "Agregar")]')
    CLOSE_PAYMENT_MODAL_BUTTON = (
        By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]'
    )
    SAVED_PAYMENT_METHOD = (By.CLASS_NAME, 'pp-value-text')

    # Requisitos del pedido
    COMMENT_INPUT = (By.ID, 'comment')
    BLANKET_SWITCH = (By.CLASS_NAME, 'switch')
    BLANKET_SWITCH_INPUT = (By.CLASS_NAME, 'switch-input')
    ICE_CREAM_PLUS_BUTTON = (By.CLASS_NAME, 'counter-plus')
    ICE_CREAM_COUNTER_VALUE = (By.CLASS_NAME, 'counter-value')

    # Reserva
    ORDER_TAXI_BUTTON = (By.CLASS_NAME, 'smart-button-wrapper')
    CAR_SEARCH_MODAL = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ---------- Direcciones ----------
    def set_from(self, address):
        self.driver.find_element(*self.FROM_FIELD).send_keys(address)

    def set_to(self, address):
        self.driver.find_element(*self.TO_FIELD).send_keys(address)

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.FROM_FIELD).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.TO_FIELD).get_property('value')

    # ---------- Tarifas ----------
    def click_call_taxi_button(self):
        self.wait.until(EC.element_to_be_clickable(self.CALL_TAXI_BUTTON)).click()

    def select_comfort_tariff(self):
        self.wait.until(EC.element_to_be_clickable(self.COMFORT_TARIFF_CARD)).click()

    def get_selected_tariff(self):
        return self.driver.find_element(*self.ACTIVE_TARIFF_TITLE).text

    def open_comfort_order_form(self, from_address, to_address):
        """Paso: ingresa la ruta, abre el formulario de pedido y elige Comfort."""
        self.set_route(from_address, to_address)
        self.click_call_taxi_button()
        self.select_comfort_tariff()

    # ---------- Número de teléfono ----------
    def set_phone_number(self, phone_number):
        self.driver.find_element(*self.PHONE_NUMBER_BUTTON).click()
        self.driver.find_element(*self.PHONE_INPUT).send_keys(phone_number)
        self.driver.find_element(*self.PHONE_NEXT_BUTTON).click()
        # El código SMS solo existe después de solicitarlo con el botón «Siguiente»
        code = helpers.retrieve_phone_code(self.driver)
        self.driver.find_element(*self.SMS_CODE_INPUT).send_keys(code)
        self.driver.find_element(*self.PHONE_CONFIRM_BUTTON).click()

    def get_phone_number(self):
        return self.driver.find_element(*self.SAVED_PHONE_NUMBER).text

    # ---------- Método de pago ----------
    def add_card(self, card_number, card_code):
        self.driver.find_element(*self.PAYMENT_METHOD_BUTTON).click()
        self.driver.find_element(*self.ADD_CARD_BUTTON).click()
        self.driver.find_element(*self.CARD_NUMBER_INPUT).send_keys(card_number)
        card_code_input = self.driver.find_element(*self.CARD_CODE_INPUT)
        card_code_input.send_keys(card_code)
        # El botón «Agregar» se habilita cuando el campo del código pierde el foco
        card_code_input.send_keys(Keys.TAB)
        self.wait.until(EC.element_to_be_clickable(self.CARD_CONFIRM_BUTTON)).click()
        self.driver.find_element(*self.CLOSE_PAYMENT_MODAL_BUTTON).click()

    def get_payment_method(self):
        return self.driver.find_element(*self.SAVED_PAYMENT_METHOD).text

    # ---------- Comentario para el conductor ----------
    def set_comment(self, message):
        self.driver.find_element(*self.COMMENT_INPUT).send_keys(message)

    def get_comment(self):
        return self.driver.find_element(*self.COMMENT_INPUT).get_property('value')

    # ---------- Manta y pañuelos ----------
    def toggle_blanket_and_handkerchiefs(self):
        self.driver.find_element(*self.BLANKET_SWITCH).click()

    def is_blanket_and_handkerchiefs_selected(self):
        return self.driver.find_element(*self.BLANKET_SWITCH_INPUT).get_property('checked')

    # ---------- Helados ----------
    def add_ice_creams(self, quantity):
        plus_button = self.driver.find_element(*self.ICE_CREAM_PLUS_BUTTON)
        for _ in range(quantity):
            plus_button.click()

    def get_ice_cream_count(self):
        return int(self.driver.find_element(*self.ICE_CREAM_COUNTER_VALUE).text)

    # ---------- Reserva ----------
    def click_order_taxi_button(self):
        self.driver.find_element(*self.ORDER_TAXI_BUTTON).click()

    def is_car_search_modal_displayed(self):
        return self.wait.until(EC.visibility_of_element_located(self.CAR_SEARCH_MODAL)).is_displayed()
