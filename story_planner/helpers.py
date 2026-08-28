import re
from story_planner.models import Note


#Helper - handle creating a single note
def create_single_note(form_dict, note):
    note.title = form_dict['title']
    note.author = form_dict['author']
    note.body = form_dict['body']
    note.next_note = form_dict['next_note']
    
    return note

#Helper - handle creating potentially multiple notes
def create_notes(form_dict):
    paragraphs = re.split(r'[\r\n]+', form_dict['body'])
    note = Note()
    success = False
    notes = []
    if len(paragraphs) > 1:
        for n_body in paragraphs:
            #Make sure the title or body meet a minimum length
            if n_body != None and (len(form_dict['title']) > 10 or len(n_body) > 10):
                next_note = Note()
                form_dict['body'] = n_body
                form_dict['next_note'] = next_note
                notes.append(create_single_note(form_dict, note))
                note = next_note

        del note
        #set last note's next_note to None
        notes[-1].next_note = None
    else:
        form_dict['next_note'] = None
        notes = create_single_note(form_dict, note)

    success = try_save_notes(notes)
    fix_notes_order(notes)
    return success
            
def try_save_notes(notes):
    success = False
    notes.reverse()
    for note in notes:
        print(note)
        try:
            note.save_with_order()
        except:
            pass
        else:
            success = True

    return success

def fix_notes_order(notes):
    n = len(notes) - 1
    mid = int(n/2)#
    for i in range(mid):
        notes[i].swap_index_with(notes[n-i].index)