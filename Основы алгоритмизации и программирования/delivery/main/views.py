from django.shortcuts import render

from .forms import DeliveryForm


def delivery(request):
    form = DeliveryForm(request.POST or None)
    price = None

    if request.method == "POST" and form.is_valid():
        price = f"{form.calculate_price():.2f}"

    return render(
        request,
        "demo/delivery.html",
        {"form": form, "price": price},
    )
