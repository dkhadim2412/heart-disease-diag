from django.contrib import admin
from django.urls import path
from accounts import views

urlpatterns = [
    path('', views.home, name="home"),
    path('register',views.register, name="register"),
    path('connexion', views.mylogin, name="login"),
    path('deconnexion', views.mylogout, name="logout")
]