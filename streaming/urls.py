from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('film/<int:pk>/', views.film_detail, name='film_detail'),
    path('rejestracja/', views.rejestracja, name='rejestracja'),
    path('login/', auth_views.LoginView.as_view(template_name='streaming/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('profil/', views.profil, name='profil'),
    path('ulubione/', views.ulubione_lista, name='ulubione'),
    path('film/<int:pk>/ulubione/', views.toggle_ulubione, name='toggle_ulubione'),
    path('film/<int:pk>/komentarz/', views.dodaj_komentarz, name='dodaj_komentarz'),
    path('komentarz/<int:pk>/usun/', views.usun_komentarz, name='usun_komentarz'),
    path('film/<int:pk>/ocena/', views.dodaj_ocene, name='dodaj_ocene'),
    path('historia/', views.historia, name='historia'),
]