
from django.shortcuts import render, redirect, get_object_or_404

from .models import Movie
from .forms import MovieForm


# View all movies
def movie_list(request):

    movies = Movie.objects.all()

    return render(request, 'movies/movie_list.html', {
        'movies': movies
    })


# Add new movie
def add_movie(request):

    if request.method == 'POST':

        form = MovieForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('movie_list')

    else:
        form = MovieForm()

    return render(request, 'movies/movie_form.html', {
        'form': form
    })


# Edit movie
def edit_movie(request, pk):

    movie = get_object_or_404(Movie, pk=pk)

    if request.method == 'POST':

        form = MovieForm(request.POST, instance=movie)

        if form.is_valid():
            form.save()
            return redirect('movie_list')

    else:
        form = MovieForm(instance=movie)

    return render(request, 'movies/movie_form.html', {
        'form': form
    })


# Delete movie
def delete_movie(request, pk):

    movie = get_object_or_404(Movie, pk=pk)

    if request.method == 'POST':
        movie.delete()
        return redirect('movie_list')

    return render(request, 'movies/movie_confirm_delete.html', {
        'movie': movie
    })


# Create your views here.
