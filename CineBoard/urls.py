from django.urls import path
from .views import *

urlpatterns = [
    path('home_page/', HomePageView.as_view(), name='home_page'),

    path('movie_detail/<int:id>/', MovieDetailView.as_view(), name='movie_detail'),
    path('movie_list/', MovieListView.as_view(), name='movie_list'),

    path('genre_list/', GenreListView.as_view(), name='genre_list'),
    path('genre_detail/<int:id>/', GenreDetailView.as_view(), name='genre_detail'),

    path('add_movie/', AddMovieView.as_view(), name='add_movie'),
    path('update_movie/<int:id>/update/', UpdateMovieView.as_view(), name='update'),
    path('delete_movie/<int:id>/delete/', DeleteMovieView.as_view(), name='delete'),

    path('search/', SearchView.as_view(), name='search'),

    path('', AuthLoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
]
