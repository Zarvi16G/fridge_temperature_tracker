from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('api/devices/', views.DeviceListCreate.as_view(), name='device-list'),
    path('api/readings/', views.ReadingListCreate.as_view(), name='reading-list'),
    path('api/alerts/', views.TemperatureAlertList.as_view(), name='alert-list'),
]