from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.views import LoginView
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.urls import reverse_lazy

from CineBoard.models import Genre, Movie
from CineBoard.forms import MovieForm


#ADD

class AddMovieView(CreateView):
    model = Movie
    form_class = MovieForm
    template_name = 'movie/add_movie.html'
    success_url = reverse_lazy('movie_list')

#READ

class MovieListView(ListView):
    model = Movie
    template_name = 'movie/movie_list.html'
    context_object_name = 'movie_list'

class HomePageView(ListView):
    model = Movie
    template_name = 'movie/home_page.html'
    context_object_name = 'movie_list'


class MovieDetailView(DetailView):
    model = Movie
    template_name = 'movie/movie_detail.html'
    context_object_name = 'movie'
    pk_url_kwarg = 'id'


class GenreListView(ListView):
    model = Genre
    template_name = 'movie/genre_list.html'
    context_object_name = 'genre'

class GenreDetailView(DetailView):
    model = Genre
    template_name = 'movie/genre.html'
    context_object_name = 'genre'
    pk_url_kwarg = 'id'

#UPDATE


class UpdateMovieView(UpdateView):
    model = Movie
    form_class = MovieForm
    template_name = 'movie/update_movie.html'
    success_url = reverse_lazy('movie_list')
    pk_url_kwarg = 'id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['movie_id'] = self.object
        return context


#DELETE

class DeleteMovieView(View):
    def get(self, request, id):
        movie = get_object_or_404(Movie, id=id)
        movie.delete()
        return redirect('movie_list')

#register

class RegisterView(CreateView):
    template_name = 'login/register.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')


class AuthLoginView(LoginView):
    template_name = 'login/login.html'
    form_class = AuthenticationForm

    def get_success_url(self):
        return reverse_lazy('home_page')





class SearchView(View):
    def get(self, request):
        query = request.GET.get('s', '')
        if query:
            movie_list = Movie.objects.filter(name__icontains=query)
        else:
            movie_list = Movie.objects.none()

        return render(
            request,
            'movie/home_page.html',
            {'movie_list': movie_list}
        )
