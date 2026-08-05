from django.shortcuts import render
from django.http import HttpResponse
from story_planner.models import Note

def list_notes(request):
    context = {"notes": Note.objects.all()}
    return render(request, "notes.html", context)

def get_note_by_id(request, note_id):
    content = "That id does not exist"
    try: 
        content = Note.objects.get(pk=note_id)
    except Exception:
        pass
    return HttpResponse(f'You have requested the note with id: {note_id}.   :{content}')

def get_note_by_index(request, note_index):
    content = "That index does not exist"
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