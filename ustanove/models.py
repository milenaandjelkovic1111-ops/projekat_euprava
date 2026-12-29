from django.db import models

class ZdravstvenaUstanova(models.Model):
    naziv = models.CharField(max_length=255)
    adresa = models.CharField(max_length=255, blank=True, null=True)
    telefon = models.CharField(max_length=100, blank=True, null=True)
    web_adresa = models.CharField(max_length=255, blank=True, null=True)
    kategorija = models.CharField(max_length=100)
    lat = models.FloatField()
    lon = models.FloatField()

    def __str__(self):
        return f"{self.naziv} ({self.kategorija})"


class SkolskaUstanova(models.Model):
    naziv = models.CharField(max_length=255)
    adresa = models.CharField(max_length=255, blank=True, null=True)
    telefon = models.CharField(max_length=100, blank=True, null=True)
    email = models.CharField(max_length=255, blank=True, null=True)
    web_adresa = models.CharField(max_length=255, blank=True, null=True)
    kategorija = models.CharField(max_length=100)
    lat = models.FloatField()
    lon = models.FloatField()

    def __str__(self):
        return f"{self.naziv} ({self.kategorija})"