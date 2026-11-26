from django.test import TestCase

from .forms import DeliveryForm


def form_data(**overrides):
    data = {
        "sender_name": "Иванов Иван Иванович",
        "phone": "+7 900 000-00-00",
        "city_from": "Москва",
        "city_to": "Казань",
        "weight": "10",
        "delivery_type": "standard",
        "promo_code": "",
        "agree": "on",
    }
    data.update(overrides)
    return data


class DeliveryFormTest(TestCase):
    def test_valid_form_calculates_price(self):
        form = DeliveryForm(data=form_data())
        self.assertTrue(form.is_valid())
        self.assertEqual(form.calculate_price(), 600.0)

    def test_express_multiplier(self):
        form = DeliveryForm(data=form_data(delivery_type="express"))
        self.assertTrue(form.is_valid())
        self.assertEqual(form.calculate_price(), 900.0)

    def test_same_cities_are_invalid(self):
        form = DeliveryForm(data=form_data(city_to="Москва"))
        self.assertFalse(form.is_valid())
        self.assertIn("city_to", form.errors)

    def test_express_weight_limit(self):
        form = DeliveryForm(data=form_data(delivery_type="express", weight="25"))
        self.assertFalse(form.is_valid())
        self.assertIn("weight", form.errors)

    def test_unknown_promo_code_is_invalid(self):
        form = DeliveryForm(data=form_data(promo_code="UNKNOWN"))
        self.assertFalse(form.is_valid())
        self.assertIn("promo_code", form.errors)

    def test_promo_code_gives_discount(self):
        form = DeliveryForm(data=form_data(promo_code="SALE10"))
        self.assertTrue(form.is_valid())
        self.assertEqual(form.calculate_price(), 540.0)
