from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import( TipoinventarioViewSet, 
InventarioprincipalViewSet, 
InventoryApiView, 
generar_reporte_inventario_medicamentos, 
generar_reporte_inventario_medicamentos_copy,
generar_reporte_inventario_dispositivos_medicos, 
generar_reporte_inventario_dispositivos_medicos_copy,
semaforizacion, 
generar_reporte_semaforizacion, 
generar_reporte_semaforizacion_dm, 
reposicion,
reporte_reposicion)
from . import views

router = DefaultRouter()
router.register(r'tipoinventarios', TipoinventarioViewSet, basename='tipoinventario')
router.register(r'inventarioprincipal', InventarioprincipalViewSet, basename='inventarioprincipal')

urlpatterns = [
    path('', include(router.urls)),
    path('getInventoryRowsJson/<str:nombre_tipo_inventario>/', InventoryApiView.as_view(), name='inventario'),
    #path('exportarExcelInventario/', views.generar_reporte_inventario_medicamentos, name='exportar_excel_inventario_medicamentos'),
    path('exportarExcelInventario/', views.generar_reporte_inventario_medicamentos_copy, name='exportar_excel_inventario_medicamentos'),
    #path('exportarExcelInventarioDM/', views.generar_reporte_inventario_dispositivos_medicos, name='exportar_excel_inventario_dispositivos_medicos'),
    path('exportarExcelInventarioDM/', views.generar_reporte_inventario_dispositivos_medicos_copy, name='exportar_excel_inventario_dispositivos_medicos'),
    path('semaforizacion/<int:id_inventory>/', views.semaforizacion, name = 'semaforizacion'),
    path('reporteSemaforizacion/', views.generar_reporte_semaforizacion, name = "reporte semaforizacion"),
    path('reporteSemaforizacionDM/', views.generar_reporte_semaforizacion_dm, name = "reporte semaforizacion dm"),
    path('reposicion/<int:id_inventory>/', views.reposicion, name='reposicion'),
    path('reporteReposicion/', views.reporte_reposicion, name='reporte_reposicion'),
] 
