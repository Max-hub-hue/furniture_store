from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('contacts/', views.contacts_view, name='contacts'),
    path('register/', views.RegisterView.as_view(), name='register'), # <- Новая строка
]