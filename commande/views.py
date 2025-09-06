from rest_framework import viewsets
from commande.models import Commande
from commande.serializers import CommandeSerializer
from core.permissions import IsOwner
from core.twlio_utils import send_sms

class CommandeViewSet(viewsets.ModelViewSet):
    queryset = Commande.objects.all()
    serializer_class = CommandeSerializer
    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        commande = serializer.save(client=self.request.user)
        numero = self.request.user.profil.numero_telephone
        if numero:
            send_sms(numero, f"Votre commande #{commande.id} a été créée avec succès !")
