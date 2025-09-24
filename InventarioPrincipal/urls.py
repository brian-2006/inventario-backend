from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import TipoinventarioViewSet

router = DefaultRouter()
router.register(r'tipoinventarios', TipoinventarioViewSet, basename='tipoinventario')

urlpatterns = router.urls
