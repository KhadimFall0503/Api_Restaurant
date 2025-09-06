from rest_framework import viewsets
from menu.models import Plat
from menu.serializers import PlatSerializer
from core.permissions import IsAdminUser

class PlatViewSet(viewsets.ModelViewSet):
    queryset = Plat.objects.all()
    serializer_class = PlatSerializer
    permission_classes = [IsAdminUser]  # Seul l'admin peut ajouter/modifier
