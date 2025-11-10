from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CrearInsumoView, RecepcionTecnicaViewSet, getRecepcionServiceView
from . import views

router = DefaultRouter()
router.register(r'recepcionTecnica', RecepcionTecnicaViewSet, basename='gestion-recepcion-tecnica')

urlpatterns = [
    path('registrarInsumo/', CrearInsumoView.as_view(), name = 'crear-insumo'),
    path('getRecpcionList/<str:tipoActa>/', getRecepcionServiceView.as_view(), name = 'get-recepcion-list' ),
    path('exportExcel/', views.exportar_excel, name ='export_excel' ),
    path('exportExcelDispositivosMedicos/', views.exportar_excel_dispositivos_medicos, name ='export_excel_dispositivos_medicos' ),
    path('', include(router.urls)),
]

