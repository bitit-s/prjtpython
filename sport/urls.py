from django.contrib import admin
from django.urls import  path

from . import views

urlpatterns = [
    path("ajoutsport/", views.ajoutsport, name="ajoutsport"),
    path("listesport/", views.listsport, name="listesport"),
    path("edit/<int:sport_id>/", views.editsport, name="editsport"),
    path("delete/<int:sport_id>/", views.deletesport, name="deletesport"),
    path("search/", views.searchsport, name="searchsport"),

]
