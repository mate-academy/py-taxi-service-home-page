from taxi import views
from taxi.views import index
from django.urls import path
app_name = "taxi"

urlpatterns = [
    path("", views.index, name="index"),
]