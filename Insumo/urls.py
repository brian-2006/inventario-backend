from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import MedicamentoViewSet, DmViewSet, ClasificaciondmViewSet, PresentacionViewSet, ProveedorViewSet, LaboratorioViewSet
from .views import ConcentracionViewSet, FormafarmaceuticaViewSet, PresentacionComercialViewSet, UnidadMedidaViewSet, PresentacionComercialDMViewSet

router = DefaultRouter()
router.register(r'medicamentos', MedicamentoViewSet, basename='Medicamento')
router.register(r'dm', DmViewSet, basename='Dm')
router.register(r'presentacion', PresentacionViewSet, basename='Presentacion')
router.register(r'clasificaciondm', ClasificaciondmViewSet, basename='Clasificaciondm')
router.register(r'proveedor', ProveedorViewSet, basename='Proveedor')
router.register(r'laboratorio', LaboratorioViewSet, basename='Laboratorio')
router.register(r'concentracion', ConcentracionViewSet, basename='Concentracion')
router.register(r'formafarmaceutica', FormafarmaceuticaViewSet, basename='Formafarmaceutica')
router.register(r'presentacioncomercial', PresentacionComercialViewSet, basename='PresentacionComercial')
router.register(r'unidadmedida', UnidadMedidaViewSet, basename = 'UnidadMedida')
router.register(r'presentaciondm', PresentacionComercialDMViewSet, basename = 'PresentacionDM')

urlpatterns = router.urls