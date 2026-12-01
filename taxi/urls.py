from django.urls import path

from taxi import views
from taxi.views import index
app_name = "taxi"

urlpatterns = [
    path("", views.index, name="index"),
]
