"""
URL configuration for notebook_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from story_planner import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('notes/', views.list_notes, name='notes'),
    path('note/id/<int:note_id>/', views.get_note_by_id, name='get_note_id'),
    path('note/index/<int:note_index>/', views.get_note_by_index, name='get_note_index'),
    path('swap_notes/', views.swap_notes, name='swap_notes'),
    path('scenes/', views.list_scenes, name='scenes',),
    path('episodes/', views.list_episodes, name='epsiodes'),
    path('convert_to_scene/', views.convert_note_to_scene, name='convert_to_scene'),
    path('convert_to_episode/', views.convert_note_to_episode, name='convert_to_episode'),

]
