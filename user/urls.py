from django.urls import path

from . import views

app_name = "user"
urlpatterns = [
    path("<int:user_id>", views.index, name="index"),
    path("profile", views.profile, name="profile"),
#    path("changeprofile", views.changeprofile, name="changeprofile")
]

