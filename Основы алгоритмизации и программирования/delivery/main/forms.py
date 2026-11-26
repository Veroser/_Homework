from django import forms

DELIVERY_TYPES = [
    ("standard", "Standard"),
    ("express", "Express"),
    ("same_day", "Same day"),
]

DELIVERY_RATES = {
    "standard": 1.0,
    "express": 1.5,
    "same_day": 2.0,
}

PROMO_CODES = {
    "SALE5": 5,
    "SALE10": 10,
    "SALE15": 15,
}


class DeliveryForm(forms.Form):
    sender_name = forms.CharField(label="ФИО отправителя", max_length=150)
    phone = forms.CharField(label="Телефон", max_length=20)
    city_from = forms.CharField(label="Город отправки", max_length=100)
    city_to = forms.CharField(label="Город получения", max_length=100)
    weight = forms.FloatField(
        label="Вес, кг",
        min_value=0.1,
        max_value=100,
        error_messages={
            "min_value": "Вес должен быть не меньше 0.1 кг",
            "max_value": "Вес должен быть не больше 100 кг",
        },
    )
    delivery_type = forms.ChoiceField(
        label="Тип доставки",
        choices=DELIVERY_TYPES,
    )
    promo_code = forms.CharField(
        label="Промокод",
        max_length=20,
        required=False,
    )
    agree = forms.BooleanField(label="Согласен с условиями")

    def clean(self):
        cleaned_data = super().clean()
        city_from = cleaned_data.get("city_from")
        city_to = cleaned_data.get("city_to")
        delivery_type = cleaned_data.get("delivery_type")
        weight = cleaned_data.get("weight")

        if city_from and city_to:
            if city_from.strip().lower() == city_to.strip().lower():
                self.add_error(
                    "city_to",
                    "Города отправки и получения не должны совпадать",
                )

        if delivery_type == "express" and weight is not None and weight > 20:
            self.add_error(
                "weight",
                "Для доставки express вес не должен превышать 20 кг",
            )

        return cleaned_data

    def clean_promo_code(self):
        code = (self.cleaned_data.get("promo_code") or "").strip().upper()
        if code and code not in PROMO_CODES:
            raise forms.ValidationError("Неизвестный промокод")
        return code

    def calculate_price(self):
        weight = self.cleaned_data["weight"]
        rate = DELIVERY_RATES[self.cleaned_data["delivery_type"]]
        price = (300 + 30 * weight) * rate

        discount = PROMO_CODES.get(self.cleaned_data.get("promo_code"), 0)
        price = price * (100 - discount) / 100

        return round(price, 2)
