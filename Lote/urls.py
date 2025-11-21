from django.urls import path
from rest_framework.routers import DefaultRouter
from Lote.views import LoteViewSet

Router = DefaultRouter()

Router.register(r'lote', LoteViewSet, basename='Lote')

urlpatterns = Router.urls