from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from story_planner.models import Episode

def list_episodes(request):
    context = {"episodes": Episode.objects.all()}
    return render(request, "episodes.html", context)

def create_episode(request):
    if request.method == "POST":
        form = EpisodeForm(request.POST)
        if form.is_valid():
            try:
                form.save()
            except:
                form.add_error(None, "It is not possible to save this episode to the database.")
            else:
                return HttpResponseRedirect(reverse("list_episodes"))
    else:
        return render(request, "create_episode.html", {'form': EpisodeForm()})