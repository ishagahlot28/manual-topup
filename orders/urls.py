from django.urls import path
from . import views

urlpatterns = [
    path("", views.topup_request_view, name="topup"),
    path("success/", views.success_view, name="success"),
]
