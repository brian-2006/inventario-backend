from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import MedicamentoViewSet, DmViewSet, ClasificaciondmViewSet, PresentacionViewSet

router = DefaultRouter()
router.register(r'medicamentos', MedicamentoViewSet, basename='Medicamento')
router.register(r'dm', DmViewSet, basename='Dm')
router.register(r'presentacion', PresentacionViewSet, basename='Presentacion')
router.register(r'clasificaciondm', ClasificaciondmViewSet, basename='Clasificaciondm')

urlpatterns = router.urls