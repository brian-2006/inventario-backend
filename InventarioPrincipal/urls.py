from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TipoinventarioViewSet, InventarioprincipalViewSet, InventoryApiView

router = DefaultRouter()
router.register(r'tipoinventarios', TipoinventarioViewSet, basename='tipoinventario')
router.register(r'inventarioprincipal', InventarioprincipalViewSet, basename='inventarioprincipal')

urlpatterns = [
    path('', include(router.urls)),
    path('getInventoryRowsJson/<str:nombre_tipo_inventario>/', InventoryApiView.as_view(), name='inventario'),
]
