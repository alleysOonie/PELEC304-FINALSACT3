from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('/api/products/')),
    path('admin/', admin.site.urls),
    path('api/', include('products.urls')),
]