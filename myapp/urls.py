from django.urls import path
from .views import home, register_view, login_view, welcome_view, logout_view

urlpatterns = [
    path("", home, name="home"),
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("welcome/", welcome_view, name="welcome"),
    path("logout/", logout_view, name="logout"),
]
