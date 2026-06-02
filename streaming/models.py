from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class Kategoria(models.Model):
    nazwa = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "Kategorie"

    def __str__(self):
        return self.nazwa


class Film(models.Model):
    tytul = models.CharField(max_length=200)
    opis = models.TextField()
    rok_produkcji = models.PositiveIntegerField()
    kategorie = models.ManyToManyField(Kategoria, blank=True, related_name='filmy')
    czas_trwania = models.PositiveIntegerField(help_text="Czas w minutach")
    miniatura = models.ImageField(upload_to='filmy/plakaty/', blank=True, null=True)
    data_dodania = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Filmy"
        ordering = ['-data_dodania']

    def __str__(self):
        return self.tytul

    def srednia_ocena(self):
        oceny = self.oceny.all()
        if oceny.exists():
            return round(oceny.aggregate(models.Avg('wartosc'))['wartosc__avg'], 1)
        return 0

    def liczba_glosow(self):
        return self.oceny.count()


class Ocena(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name='oceny')
    uzytkownik = models.ForeignKey(User, on_delete=models.CASCADE)
    wartosc = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )

    class Meta:
        unique_together = ('film', 'uzytkownik')
        verbose_name_plural = "Oceny"

    def __str__(self):
        return f"{self.uzytkownik} - {self.film} ({self.wartosc})"


class Komentarz(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name='komentarze')
    uzytkownik = models.ForeignKey(User, on_delete=models.CASCADE)
    tresc = models.TextField()
    data_dodania = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Komentarze"
        ordering = ['-data_dodania']

    def __str__(self):
        return f"{self.uzytkownik} - {self.film}"


class Ulubione(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE)
    uzytkownik = models.ForeignKey(User, on_delete=models.CASCADE)
    data_dodania = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('film', 'uzytkownik')
        verbose_name_plural = "Ulubione"


class HistoriaOgladania(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE)
    uzytkownik = models.ForeignKey(User, on_delete=models.CASCADE)
    data_ogladania = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('film', 'uzytkownik')
        verbose_name_plural = "Historia oglądania"
        ordering = ['-data_ogladania']