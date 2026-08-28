from django.shortcuts import render, reverse
from django.http import HttpResponse, HttpResponseRedirect
from story_planner.models import Note, Scene, Episode
from story_planner.forms import NoteForm
from story_planner.helpers import create_notes

def list_notes(request):
    context = {"notes": Note.objects.filter(author=request.user).order_by('index')}
    return render(request, "notes.html", context)

def get_note_by_id(request, note_id):
    context = {}
    try: 
        context["note"] = Note.objects.get(pk=note_id)
    except Exception as e:
        context["error"] = e
    return render(request, "view_note.html", context)

def get_note_by_index(request, note_index):
    content = f'That index does not exist for user {request.user}'
    try: 
        content = Note.objects.filter(author=request.user).get(index=note_index)
    except Exception:
        pass
    return HttpResponse(f'You have requested the note with index: {note_index}.   :{content}')

def swap_notes(request):
    index1 = request.GET['index1']
    index2 = request.GET['index2']
    try:
        note1 = Note.objects.filter(author=request.user).get(index=index1)
        note2 = Note.objects.filter(author=request.user).get(index=index2)
        note1.swap_index_with(index2)
        return HttpResponse(f'Successfully swapped the note orders {index1} and {index2}.')
    except Exception as e:
        return HttpResponse(f'Failed to swap note orders {index1} and {index2}.   :>{e}')

def convert_note_to_scene(request):
    note_id = request.GET['note']
    context = {"scenes": Scene.objects.all()}
    try:
        note = Note.objects.filter(author=request.user).get(pk=note_id)
        Scene.objects.create(
            title=note.title,
            description=note.body,
        )
    except Exception as e:
        context["error"] = e
    
    return render(request, "scenes.html", context)

def convert_note_to_episode(request):
    note_id = request.GET['note']
    context = {"episodes": Episode.objects.all()}
    try:
        note = Note.objects.filter(author=request.user).get(pk=note_id)
        Episode.objects.create(
            title=note.title,
            description=note.body,
        )
    except Exception as e:
        context["error"] = e
    
    return render(request, "episodes.html", context)

def create_note(request):
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            n_form = {
                'title': form.cleaned_data['title'],
                'author': request.user,
                'body': form.cleaned_data['body']}
            success = create_notes(n_form)
            if success:
                return HttpResponseRedirect(reverse("list_notes"))
            else:
                form.add_error(None, "It is not possible to save this note to the database - Failed save.")
                return render(request, "create_note.html", {'form': form})
        else:
            form.add_error(None, "It is not possible to save this note to the database - Invalid.")
            return render(request, "create_note.html", {'form': form})
    
    return render(request, "create_note.html", {'form': NoteForm()})