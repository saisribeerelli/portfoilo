from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('send_message/', views.home, name='send_message'),
    path('download-cv/', views.download_cv, name='download_cv'),
]
