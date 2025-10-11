from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'), 
    path('add/', views.add_track, name='add_track'), 
    path('delete/<int:track_id>/', views.delete_track, name='delete_track'), 
]
