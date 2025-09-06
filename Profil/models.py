from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Profil(models.Model):
    utilisateur = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profil")
    numero_telephone = models.CharField("Numéro de téléphone", max_length=20, blank=True, null=True)
    adresse = models.CharField("Adresse", max_length=255, blank=True, null=True)
    photo = models.ImageField("Photo de profil", upload_to="upload/photo_profil", blank=True, null=True)
    role = models.CharField("Rôle", max_length=20, choices=[("client", "Client"), ("admin", "Admin")], default="client")

    def __str__(self):
        return f"Profil de {self.utilisateur.username}"
