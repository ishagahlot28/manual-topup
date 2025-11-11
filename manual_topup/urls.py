from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from orders import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.topup_request_view, name='topup'),
    path('success/', views.success_view, name='success'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
