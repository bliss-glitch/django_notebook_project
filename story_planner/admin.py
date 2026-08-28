from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils import timezone
from story_planner.models import *


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff']
    list_filter = ['is_staff', 'is_superuser']
    search_fields = ['username', 'email', 'first_name', 'last_name']

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['id', 'index', 'author', 'title', 'body', 'next_note_preview']
    list_filter = ['author']
    search_fields = ['title', 'body', 'author']

    def next_note_preview(self, obj):
        return str(obj.next_note)[:50] + '...' if len(str(obj.next_note)) > 50 else obj.next_note
    next_note_preview.short_description = 'next note'

@admin.register(Episode)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'description']
    search_fields = ['title', 'description']

@admin.register(Scene)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'script']
    search_fields = ['title', 'description']

@admin.register(EpisodeScene)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['episode', 'scene', 'scene_number']
    search_fields = ['episode', 'scene', 'scene_number']