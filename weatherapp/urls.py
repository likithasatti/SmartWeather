from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),            # Home page with welcome screen
    path('weather/', views.weather_view, name='weather-home'),  # Main weather app
]
