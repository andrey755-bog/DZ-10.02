from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('game/<int:game_id>/', views.game_detail, name='game_detail'),
    path('best-of-month/', views.best_of_month, name='best_of_month'),
    path('classic-collection/', views.classic_collection, name='classic_collection'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]