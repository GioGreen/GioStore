# python
from django.urls import path
from django.views.generic.base import RedirectView
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', RedirectView.as_view(url='/', permanent=True), name='home-redirect'),
    path('ping/', views.ping, name='ping'),
]
