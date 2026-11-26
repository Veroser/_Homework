from django.urls import path

from . import views

urlpatterns = [
    path("", views.movie_list, name="movie_list"),
    path("movie/add/", views.add_movie, name="add_movie"),
    path("director/add/", views.add_director, name="add_director"),
    path("genre/add/", views.add_genre, name="add_genre"),
]
