from django.contrib import admin

from .models import Director, Genre, Movie


@admin.register(Director)
class DirectorAdmin(admin.ModelAdmin):
    list_display = ("name", "country")
    search_fields = ("name",)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "year", "rating", "duration_minutes", "director", "genre")
    list_filter = ("genre",)
    search_fields = ("title",)
