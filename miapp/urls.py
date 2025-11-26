from django.urls import path
from . import views 
urlpatterns = [
    path("home/",views.home, name = "home"),
    path("respuesta/", views.respuesta, name="respuesta"),
]