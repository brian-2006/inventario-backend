from django.urls import path, include
from .views import CreateRequestView, ListRequestView

urlpatterns = [
    path('createRequest/', CreateRequestView.as_view(), name = "create-request"),
    path('getRequestListByStatus/<str:status>/', ListRequestView.as_view(), name = "get-request-by-status")
]