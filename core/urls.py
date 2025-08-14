from django.urls import path
from .views import HelloView, AdminOnlyView, RegisterAPIView

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('hello/', HelloView.as_view(), name='hello'),
    path('admin-only/', AdminOnlyView.as_view(), name='admin-only'),
]
