from django.db import models

class Genre(models.Model):
    name = models.CharField(max_length=100,verbose_name='название жанра:')

    def __str__(self):
        return self.name
    
    class Meta():
        verbose_name = 'Жанр'
        verbose_name_plural = "Жанры"

class Movie(models.Model):
    name = models.CharField(max_length=200,verbose_name='название фильма:')
    description = models.TextField(max_length=1000,verbose_name='описание фильма:')
    genre_movie = models.ForeignKey(Genre, on_delete=models.PROTECT , verbose_name='жанр фильма',related_name='genre_mavie')
    data = models.DateTimeField(auto_now_add=True)
    MARKS = (
        ('⭐','⭐'),
        ('⭐⭐','⭐⭐'),
        ('⭐⭐⭐','⭐⭐⭐'),
        ('⭐⭐⭐⭐','⭐⭐⭐⭐'),
        ('⭐⭐⭐⭐⭐','⭐⭐⭐⭐⭐'),
    )
    marks = models.CharField(max_length=100,verbose_name='рейтинг:',choices=MARKS,default='',null=True,blank=True)
    hashtags = models.CharField(max_length=100,verbose_name='теги',null=True,blank=True)
    
    def __str__(self):
        return self.name
    
    class Meta():
        verbose_name = 'фильм'
        verbose_name_plural = 'фильмы'