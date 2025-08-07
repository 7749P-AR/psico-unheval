from django.urls import path
from . import views


urlpatterns = [
    path('', views.login_view, name='login'), 
    path('panel/', views.panel_principal, name='panel_principal'),
]
