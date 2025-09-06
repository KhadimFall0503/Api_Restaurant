from django.db import models
from django.contrib.auth.models import User

class Reservation(models.Model):
    STATUT_CHOICES = [
        ("En attente", "En attente"),
        ("Confirmée", "Confirmée"),
        ("Annulée", "Annulée"),
    ]
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reservations")
    date_reservation = models.DateField()
    heure_reservation = models.TimeField()
    nombre_personnes = models.PositiveIntegerField(default=1)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="En attente")
    cree_le = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Réservation {self.client.username} - {self.date_reservation} {self.heure_reservation}"
