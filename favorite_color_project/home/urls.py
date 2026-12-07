from django.urls import path
from . import views

urlpatterns = [
    path('', views.color_form, name='color_form'),
    path('result/', views.result, name='result'),
]