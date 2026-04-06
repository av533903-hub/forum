from django.urls import path

from . import views

app_name = "login"
urlpatterns = [
    path("", views.index, name="index"),
    path('logging_in/', views.logging_in, name="logging_in"),
    path("register/", views.register, name="register"),
    path("registering/", views.registering, name="registering"),
    path("logout/", views.logout_view, name="logout"),
    path("error", views.error, name="error"),
    path("succes", views.succes, name="succes")
]

