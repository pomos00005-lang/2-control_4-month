from django import forms
from CineBoard.models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['name','description','genre_movie']
