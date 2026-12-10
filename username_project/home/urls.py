from django.urls import path
from . import views

urlpatterns = [
    path('', views.username, name='username'),
    path('result/', views.result, name='result'),
]