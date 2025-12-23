from django.urls import path, include
from .views import CreateRequestView, ListRequestView, DeleteRequestView, DenyRequestView, GetRequestListByUserAndStatusView, DiscountRequestView

urlpatterns = [
    path('createRequest/', CreateRequestView.as_view(), name = "create-request"),
    path('getRequestListByStatus/<str:status>/', ListRequestView.as_view(), name = "get-request-by-status"),
    path('ValidateRequest/', DeleteRequestView.as_view(), name = "validate-request"),
    path('DenyRequest/', DenyRequestView.as_view(), name = "deny-request"),
    path('getRequestListByUserAndStatus/<str:status_param>/<int:id_user>/', GetRequestListByUserAndStatusView.as_view(), name = "get-request-list-by-user"),
    path('discountRequest/', DiscountRequestView.as_view(), name = "discount-request"),
]