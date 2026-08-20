from django.shortcuts import render
from django.http import HttpResponse
from story_planner.models import Scene

def list_scenes(request):
    context = {"scenes": Scene.objects.all()}
    return render(request, "scenes.html", context)