from selenium import webdriver

import data
import helpers
from pages import UrbanRoutesPage


class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        # no modificar
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(5)
        # Revisa que la URL no ha expirado
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Connected to the Urban Routes server")
        else:
            print("Cannot connect to Urban Routes. Check the server is on and still running")

    def open_page(self):
        """Abre Urban Routes y devuelve un objeto de página nuevo para cada prueba."""
        self.driver.get(data.URBAN_ROUTES_URL)
        return UrbanRoutesPage(self.driver)

    def test_set_route(self):
        page = self.open_page()
        page.set_route(data.ADDRESS_FROM, data.ADDRESS_TO)

        assert page.get_from() == data.ADDRESS_FROM
        assert page.get_to() == data.ADDRESS_TO

    def test_select_plan(self):
        page = self.open_page()
        page.open_comfort_order_form(data.ADDRESS_FROM, data.ADDRESS_TO)

        assert page.get_selected_tariff() == 'Comfort'

    def test_fill_phone_number(self):
        page = self.open_page()
        page.open_comfort_order_form(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.set_phone_number(data.PHONE_NUMBER)

        assert page.get_phone_number() == data.PHONE_NUMBER

    def test_fill_card(self):
        page = self.open_page()
        page.open_comfort_order_form(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.add_card(data.CARD_NUMBER, data.CARD_CODE)

        assert page.get_payment_method() == 'Tarjeta'

    def test_comment_for_driver(self):
        page = self.open_page()
        page.open_comfort_order_form(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.set_comment(data.MESSAGE_FOR_DRIVER)

        assert page.get_comment() == data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        page = self.open_page()
        page.open_comfort_order_form(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.toggle_blanket_and_handkerchiefs()

        assert page.is_blanket_and_handkerchiefs_selected()

    def test_order_2_ice_creams(self):
        page = self.open_page()
        page.open_comfort_order_form(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.add_ice_creams(2)

        assert page.get_ice_cream_count() == 2

    def test_car_search_model_appears(self):
        page = self.open_page()
        page.open_comfort_order_form(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.set_comment(data.MESSAGE_FOR_DRIVER)
        page.click_order_taxi_button()

        assert page.is_car_search_modal_displayed()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
