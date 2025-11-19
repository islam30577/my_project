from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tasks.urls')),      # главная страница = задачи
    path('users/', include('users.urls')),
    path('timer/', include('timers.urls')),
    path('analytics/', include('analytics.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('users/', include('users.urls')),

]

