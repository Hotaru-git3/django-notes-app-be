from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('first_app.urls')),  # ← Semua endpoint app lo di bawah /api/
]