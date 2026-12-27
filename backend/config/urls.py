from django.contrib import admin
from django.urls import path
from routing.views import health
from routing.views import health, calculate_risk

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/health/', health),
    path('api/risk/', calculate_risk),
]