from rest_framework import serializers
from .models import Commande, ArticleCommande
from menu.serializers import PlatSerializer

class ArticleCommandeSerializer(serializers.ModelSerializer):
    plat = PlatSerializer(read_only=True)
    
    class Meta:
        model = ArticleCommande
        fields = ["plat", "quantite"]

class CommandeSerializer(serializers.ModelSerializer):
    articles = ArticleCommandeSerializer(source="articlecommande_set", many=True, read_only=True)
    
    class Meta:
        model = Commande
        fields ='__all__'
