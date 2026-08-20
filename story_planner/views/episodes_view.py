from django.shortcuts import render
from django.http import HttpResponse
from story_planner.models import Episode

def list_episodes(request):
    context = {"episodes": Episode.objects.all()}
    return render(request, "episodes.html", context)