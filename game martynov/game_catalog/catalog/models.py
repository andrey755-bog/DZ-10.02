from django.db import models
from django.contrib.auth.models import User


class Game(models.Model):
    GAME_TYPES = [
        ('video', 'Видеоигра'),
        ('board', 'Настольная игра'),
    ]

    title = models.CharField(max_length=200, verbose_name='Название')
    genre = models.CharField(max_length=100, verbose_name='Жанр')
    rating = models.FloatField(default=0.0, verbose_name='Рейтинг')
    cover = models.ImageField(upload_to='covers/', verbose_name='Обложка', null=True, blank=True)
    cover_url = models.URLField(verbose_name='URL обложки', blank=True)
    description = models.TextField(verbose_name='Описание')
    game_type = models.CharField(max_length=10, choices=GAME_TYPES, verbose_name='Тип игры')

    # Для видеоигр
    system_requirements = models.TextField(verbose_name='Системные требования', blank=True)

    # Для настольных игр
    game_duration = models.CharField(max_length=100, verbose_name='Длительность партии', blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Игра'
        verbose_name_plural = 'Игры'


class Review(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(verbose_name='Отзыв')
    rating = models.IntegerField(verbose_name='Оценка', default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} - {self.game.title}'