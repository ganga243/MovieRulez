
from django.db import models
from django.core.validators import MinValueValidator


class Movie(models.Model):

    # Movie Genre Choices
    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Comedy', 'Comedy'),
        ('Drama', 'Drama'),
        ('Horror', 'Horror'),
        ('Other', 'Other'),
    ]

    # Movie Title
    title = models.CharField(max_length=150)

    # Movie Genre
    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES
    )

    # Movie Release Year
    release_year = models.PositiveIntegerField(
        validators=[MinValueValidator(1900)]
    )

    # Watched or Not
    is_watched = models.BooleanField(default=False)

    # Display Movie Title
    def __str__(self):
        return self.title
