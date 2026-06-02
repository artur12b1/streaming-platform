from django.contrib import admin
from .models import Film, Kategoria, Ocena, Komentarz, Ulubione, HistoriaOgladania


@admin.register(Kategoria)
class KategoriaAdmin(admin.ModelAdmin):
    list_display = ['nazwa']


@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ['tytul', 'rok_produkcji', 'czas_trwania', 'data_dodania']
    list_filter = ['kategorie', 'rok_produkcji']
    search_fields = ['tytul', 'opis']
    filter_horizontal = ['kategorie']


@admin.register(Ocena)
class OcenaAdmin(admin.ModelAdmin):
    list_display = ['film', 'uzytkownik', 'wartosc']


@admin.register(Komentarz)
class KomentarzAdmin(admin.ModelAdmin):
    list_display = ['film', 'uzytkownik', 'data_dodania']


admin.site.register(Ulubione)
admin.site.register(HistoriaOgladania)