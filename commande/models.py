from django.db import models
from django.contrib.auth.models import User
from menu.models import Plat

class Commande(models.Model):
    STATUT_CHOICES = [
        ("En attente", "En attente"),
        ("Payée", "Payée"),
        ("Annulée", "Annulée"),
        ("Livrée", "Livrée"),
    ]
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name="commandes")
    plats = models.ManyToManyField(Plat, through="ArticleCommande")
    prix_total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="En attente")
    livraison = models.BooleanField(default=False)
    cree_le = models.DateTimeField(auto_now_add=True)

class ArticleCommande(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE,null=True)
    plat = models.ForeignKey(Plat, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)
