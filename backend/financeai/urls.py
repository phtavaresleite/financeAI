from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/auth/', include('apps.users.urls')),
    path('api/v1/', include('apps.transactions.urls')),
    path('api/v1/', include('apps.categories.urls')),
    path('api/v1/', include('apps.analytics.urls')),
    path('api/v1/ai/', include('apps.ai_module.urls')),
]