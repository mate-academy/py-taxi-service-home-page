from taxi.models import Driver, Manufacturer, Car
from django.http import HttpResponse

from django.shortcuts import render


def index(request):
    context = {
        "num_cars": Car.objects.count(),
        "num_drivers": Driver.objects.count(),
        "num_manufacturers": Manufacturer.objects.count(),
    }
    return render(request, "taxi/index.html", context=context)
