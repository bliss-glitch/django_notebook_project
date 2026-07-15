from django.shortcuts import render
from story_planner.models import Note

def notes(request):
    context = {"notes": Note.objects.all()}
    return render(request, "notes.html", context)