from rest_framework import serializers
from .models import Profil
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields ='__all__'

class ProfilSerializer(serializers.ModelSerializer):
    utilisateur = UserSerializer(read_only=True)

    class Meta:
        model = Profil
        fields = ["utilisateur", "numero_telephone", "adresse", "photo", "role"]
