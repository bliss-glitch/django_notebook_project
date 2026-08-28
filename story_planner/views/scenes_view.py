from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from story_planner.models import Scene

def list_scenes(request):
    context = {"scenes": Scene.objects.all()}
    return render(request, "scenes.html", context)

def create_scene(request):
    if request.method == "POST":
        form = SceneForm(request.POST)
        if form.is_valid():
            try:
                form.save()
            except:
                form.add_error(None, "It is not possible to save this scene to the database.")
            else:
                return HttpResponseRedirect(reverse("list_scenes"))
    else:
        return render(request, "create_scene.html", {'form': SceneForm()})