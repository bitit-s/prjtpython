from django.contrib import admin
from django.urls import  path

from . import views

urlpatterns = [
    path("", views.listcoach, name="listcoach"),
    path("ajoutcoach/", views.ajoutcoach, name="ajoutcoach"),
    path("editcoach/<int:coach_id>/", views.editcoach, name="editcoach"),
    path("deletecoach/<int:coach_id>/", views.deletecoach, name="deletecoach"),
    path("searchcoach/", views.searchcoach, name="searchcoach")
]