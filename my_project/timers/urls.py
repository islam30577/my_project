from django.urls import path
from . import views

urlpatterns = [
    path('start/<int:task_id>/', views.timer_start, name='timer_start'),
    path('stop/<int:task_id>/', views.timer_stop, name='timer_stop'),
    path('history/', views.timer_history, name='timer_history'),
]
