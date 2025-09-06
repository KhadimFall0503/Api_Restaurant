from rest_framework import serializers

class TableauDeBordSerializer(serializers.Serializer):
    reservations_total = serializers.IntegerField()
    commandes_total = serializers.IntegerField()
    chiffre_affaires = serializers.DecimalField(max_digits=10, decimal_places=2)
