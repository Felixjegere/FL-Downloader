from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('get-info/', views.get_video_info, name='get_video_info'),
    path('download/', views.download_video, name='download_video'),
    path('download-status/<str:download_id>/', views.download_status, name='download_status'),
    path('download-file/<str:download_id>/', views.download_file, name='download_file'),
]