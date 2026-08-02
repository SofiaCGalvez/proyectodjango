from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('videos/', views.lista_videos, name='lista_videos'),
    path('videos/<int:video_id>/eliminar/', views.eliminar_video, name='eliminar_video'),
]

