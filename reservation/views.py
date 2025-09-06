from rest_framework import viewsets
from reservation.models import Reservation
from reservation.serializers import ReservationSerializer
from core.permissions import IsOwner
from core.twlio_utils import send_sms

class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer
    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        reservation = serializer.save(client=self.request.user)
        numero = self.request.user.profil.numero_telephone
        if numero:
            send_sms(numero, f"Votre réservation du {reservation.date_reservation} à {reservation.heure_reservation} a été confirmée !")
