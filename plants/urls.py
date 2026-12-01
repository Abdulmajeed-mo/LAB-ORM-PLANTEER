
from django.urls import path

from . import views


app_name = "plants"

urlpatterns = [
    path("all/", views.all_plants, name="all"),
    path("search/", views.search_plants, name="search"),
    path("new/", views.add_plant, name="new"),
    path(
        "<int:plant_id>/detail/",
        views.plant_detail,
        name="detail"
    ),
    path(
        "<int:plant_id>/update/",
        views.update_plant,
        name="update"
    ),
    path(
        "<int:plant_id>/delete/",
        views.delete_plant,
        name="delete"
    ),
    path("countries/<int:country_id>/", views.country_detail, name="country_detail"),
]
