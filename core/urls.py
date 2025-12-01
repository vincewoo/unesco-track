from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/sites/', views.site_list_api, name='api_sites'),
    path('api/sites/<int:site_id>/status/', views.update_site_status, name='api_update_status'),
    path('api/metrics/', views.metrics_api, name='api_metrics'),
]
