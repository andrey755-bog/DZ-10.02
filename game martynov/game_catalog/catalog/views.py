from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Game, Review

def index(request):
    games = Game.objects.all()  # Показываем первые 3 игры
    return render(request, 'catalog/index.html', {'games': games})

def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    return render(request, 'catalog/game_detail.html', {'game': game})

def best_of_month(request):
    games = Game.objects.filter(rating__gte=4.5)[:3]  # Игры с рейтингом выше 4.5
    return render(request, 'catalog/best_of_month.html', {'games': games})

def classic_collection(request):
    games = Game.objects.filter(genre__icontains='классика')[:3]
    return render(request, 'catalog/classic_collection.html', {'games': games})

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'catalog/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'catalog/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('index')