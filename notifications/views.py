from rest_framework.views import APIView
from rest_framework.response import Response
from notifications.models import Notification
from notifications.serializers import NotificationSerializer

class NotificationView(APIView):
    def get(self, request):
        notifications = Notification.objects.filter(utilisateur=request.user)
        serializer = NotificationSerializer(notifications, many=True)
        return Response(serializer.data)
