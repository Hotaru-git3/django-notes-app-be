from django.urls import path
from . import views

urlpatterns = [
    path('movies', views.movie_list),        # GET (all) + POST
    path('movies/<int:pk>', views.movie_detail),  # GET (detail) + PUT + DELETE
]