from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from reservation.views import ReservationViewSet
from menu.views import PlatViewSet
from commande.views import CommandeViewSet
from Profil.views import ProfilViewSet
from notifications.views import NotificationView
from tableau_bord.views import tableau_bord
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register(r"reservations", ReservationViewSet, basename="reservation")
router.register(r"menu", PlatViewSet, basename="menu")
router.register(r"commande", CommandeViewSet, basename="commande")
router.register(r"profils", ProfilViewSet, basename="profil")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),

    # Notifications et tableau de bord
    path("api/notifications/", NotificationView.as_view()),
    path("api/tableau_bord/", tableau_bord),

    # Authentification Djoser + JWT
    path("api/auth/", include("djoser.urls")),            # inscription, mot de passe...
    path("api/auth/", include("djoser.urls.jwt")),        # JWT login/refresh
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
