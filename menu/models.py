from django.db import models

class Plat(models.Model):
    nom = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=8, decimal_places=2)
    disponible = models.BooleanField(default=True)
    allergenes = models.CharField(max_length=255, blank=True)
    photo = models.ImageField(upload_to="upload/plats", blank=True, null=True)

    def __str__(self):
        return self.nom
