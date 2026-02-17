from django.core.management.base import BaseCommand
from catalog.models import Game


class Command(BaseCommand):
    help = 'Добавляет тестовые игры'

    def handle(self, *args, **options):
        games = [
            {
                'title': 'CS2',
                'genre': 'Шутер',
                'rating': 8.5,
                'cover_url': 'https://via.placeholder.com/300x200?text=CS2',
                'description': 'Counter-Strike 2 - культовый командный шутер от первого лица.',
                'game_type': 'video',
                'system_requirements': 'ОС: Windows 10, Процессор: Intel Core i5, ОЗУ: 8 ГБ'
            },
            {
                'title': 'Brawl Stars',
                'genre': 'MOBA',
                'rating': 8.0,
                'cover_url': 'https://via.placeholder.com/300x200?text=Brawl+Stars',
                'description': 'Brawl Stars - динамичная мобильная игра от Supercell.',
                'game_type': 'video',
                'system_requirements': 'Android 5.0+ или iOS 10.0+, 2 ГБ ОЗУ'
            },
            {
                'title': 'Rush Royal',
                'genre': 'Стратегия',
                'rating': 7.5,
                'cover_url': 'https://via.placeholder.com/300x200?text=Rush+Royal',
                'description': 'Rush Royal - захватывающая настольная стратегия.',
                'game_type': 'board',
                'game_duration': '30-45 минут'
            }
        ]

        for game_data in games:
            Game.objects.get_or_create(**game_data)
            self.stdout.write(f'Добавлена игра: {game_data["title"]}')

        self.stdout.write(self.style.SUCCESS('Все игры успешно добавлены!'))