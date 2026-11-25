import data
import helpers


class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        # Verifica que el servidor de Urban Routes esté activo antes de las pruebas
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado al servidor de Urban Routes")
        else:
            print("No se puede conectar a Urban Routes, verifica que el servidor esté encendido.")

    def test_set_route(self):
        # Establecerá las direcciones "Desde" y "Hasta"
        # Agregar en S9
        pass

    def test_select_plan(self):
        # Seleccionará la tarifa Comfort
        # Agregar en S9
        pass

    def test_fill_phone_number(self):
        # Ingresará y confirmará el número de teléfono
        # Agregar en S9
        pass

    def test_fill_card(self):
        # Agregará la tarjeta como método de pago
        # Agregar en S9
        pass

    def test_comment_for_driver(self):
        # Escribirá un mensaje para el conductor
        # Agregar en S9
        pass

    def test_order_blanket_and_handkerchiefs(self):
        # Pedirá una manta y pañuelos
        # Agregar en S9
        pass

    def test_order_2_ice_creams(self):
        # Pedirá 2 helados
        for i in range(2):
            # Agregar en S9
            pass

    def test_car_search_model_appears(self):
        # Verificará que aparezca el modal de búsqueda de automóvil
        # Agregar en S9
        pass
