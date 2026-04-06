from django.urls import path

from . import views

app_name = "post"
urlpatterns = [
    path("", views.index, name="index"),
    path("<int:post_id>/", views.detail, name="detail"),
    path('create/', views.create, name="create"),
    path('created/', views.created, name="created"),
    path("<int:post_id>/comment/", views.comment, name = "comment"),
    path('<int:post_id>/commented/', views.commented, name = "commented")
]

