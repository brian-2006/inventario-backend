from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import TipoinventarioViewSet, InventarioprincipalViewSet

router = DefaultRouter()
router.register(r'tipoinventarios', TipoinventarioViewSet, basename='tipoinventario')
router.register(r'inventarioprincipal', InventarioprincipalViewSet, basename='inventarioprincipal')

urlpatterns = router.urls
