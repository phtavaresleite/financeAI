from django.urls import path
from . import views

urlpatterns = [
    path('forecast/', views.forecast_view, name='forecast'),
    path('anomalies/', views.anomalies_view, name='anomalies'),
    path('insights/', views.insights_view, name='insights'),
    path('runway/', views.runway_view, name='runway'),
]