from rest_framework.decorators import api_view
from rest_framework.response import Response
from reservation.models import Reservation
from commande.models import Commande

@api_view(['GET'])
def tableau_bord(request):
    reservations_total = Reservation.objects.count()
    commandes_total = Commande.objects.count()
    chiffre_affaires = sum(c.prix_total for c in Commande.objects.all())

    data = {
        "reservations_total": reservations_total,
        "commandes_total": commandes_total,
        "chiffre_affaires": chiffre_affaires
    }
    return Response(data)
