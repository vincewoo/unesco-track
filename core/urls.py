from django.urls import path
from . import views
from . import views_auth

urlpatterns = [
    path('', views.index, name='index'),
    path('signup/', views_auth.SignUpView.as_view(), name='signup'),
    path('api/sites/', views.site_list_api, name='api_sites'),
    path('api/sites/<int:site_id>/status/', views.update_site_status, name='api_update_status'),
    path('api/metrics/', views.metrics_api, name='api_metrics'),
]
