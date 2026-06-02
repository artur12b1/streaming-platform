from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from .models import Film, Kategoria, Ocena, Komentarz, Ulubione, HistoriaOgladania
from .forms import RejestrForm, ProfilForm, KomentarzForm, OcenaForm


def home(request):
    query = request.GET.get('q', '')
    kategoria_id = request.GET.get('kategoria', '')
    filmy = Film.objects.all()

    if query:
        filmy = filmy.filter(Q(tytul__icontains=query))
    if kategoria_id:
        filmy = filmy.filter(kategorie__id=kategoria_id)
    filmy = filmy.distinct()

    najnowsze = Film.objects.all()[:6]
    kategorie = Kategoria.objects.all()

    return render(request, 'streaming/home.html', {
        'filmy': filmy,
        'najnowsze': najnowsze,
        'kategorie': kategorie,
        'query': query,
        'wybrana_kategoria': kategoria_id,
    })


def film_detail(request, pk):
    film = get_object_or_404(Film, pk=pk)
    komentarze = film.komentarze.all()
    user_ocena = None
    is_ulubiony = False

    if request.user.is_authenticated:
        HistoriaOgladania.objects.update_or_create(
            film=film,
            uzytkownik=request.user,
            defaults={'data_ogladania': timezone.now()}
        )
        user_ocena = Ocena.objects.filter(film=film, uzytkownik=request.user).first()
        is_ulubiony = Ulubione.objects.filter(film=film, uzytkownik=request.user).exists()

    komentarz_form = KomentarzForm()
    ocena_form = OcenaForm(instance=user_ocena)

    return render(request, 'streaming/film_detail.html', {
        'film': film,
        'komentarze': komentarze,
        'komentarz_form': komentarz_form,
        'ocena_form': ocena_form,
        'user_ocena': user_ocena,
        'is_ulubiony': is_ulubiony,
    })


def rejestracja(request):
    if request.method == 'POST':
        form = RejestrForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Konto zostało utworzone!')
            return redirect('home')
    else:
        form = RejestrForm()
    return render(request, 'streaming/rejestracja.html', {'form': form})


@login_required
def profil(request):
    if request.method == 'POST':
        form = ProfilForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil zaktualizowany!')
            return redirect('profil')
    else:
        form = ProfilForm(instance=request.user)
    return render(request, 'streaming/profil.html', {'form': form})


@login_required
def toggle_ulubione(request, pk):
    film = get_object_or_404(Film, pk=pk)
    ulubione, created = Ulubione.objects.get_or_create(film=film, uzytkownik=request.user)
    if not created:
        ulubione.delete()
        messages.info(request, 'Usunięto z ulubionych.')
    else:
        messages.success(request, 'Dodano do ulubionych!')
    return redirect('film_detail', pk=pk)


@login_required
def ulubione_lista(request):
    ulubione = Ulubione.objects.filter(uzytkownik=request.user).select_related('film')
    return render(request, 'streaming/ulubione.html', {'ulubione': ulubione})


@login_required
def dodaj_komentarz(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if request.method == 'POST':
        form = KomentarzForm(request.POST)
        if form.is_valid():
            komentarz = form.save(commit=False)
            komentarz.film = film
            komentarz.uzytkownik = request.user
            komentarz.save()
            messages.success(request, 'Komentarz dodany!')
    return redirect('film_detail', pk=pk)


@login_required
def usun_komentarz(request, pk):
    komentarz = get_object_or_404(Komentarz, pk=pk, uzytkownik=request.user)
    film_pk = komentarz.film.pk
    komentarz.delete()
    messages.info(request, 'Komentarz usunięty.')
    return redirect('film_detail', pk=film_pk)


@login_required
def dodaj_ocene(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if request.method == 'POST':
        form = OcenaForm(request.POST)
        if form.is_valid():
            Ocena.objects.update_or_create(
                film=film,
                uzytkownik=request.user,
                defaults={'wartosc': form.cleaned_data['wartosc']}
            )
            messages.success(request, 'Ocena zapisana!')
    return redirect('film_detail', pk=pk)


@login_required
def historia(request):
    historia = HistoriaOgladania.objects.filter(
        uzytkownik=request.user
    ).select_related('film')
    return render(request, 'streaming/historia.html', {'historia': historia})