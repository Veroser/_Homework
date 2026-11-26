from django.shortcuts import redirect, render

from .forms import DirectorForm, GenreForm, MovieForm
from .models import Movie


def movie_list(request):
    movies = Movie.objects.select_related("director", "genre").all()
    return render(request, "cinema/movie_list.html", {"movies": movies})


def add_movie(request):
    form = MovieForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("movie_list")
    return render(
        request,
        "cinema/form.html",
        {"form": form, "title": "Добавить фильм"},
    )


def add_director(request):
    form = DirectorForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("movie_list")
    return render(
        request,
        "cinema/form.html",
        {"form": form, "title": "Добавить режиссёра"},
    )


def add_genre(request):
    form = GenreForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("movie_list")
    return render(
        request,
        "cinema/form.html",
        {"form": form, "title": "Добавить жанр"},
    )
