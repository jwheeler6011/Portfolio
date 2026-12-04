from django.shortcuts import render, get_object_or_404, redirect
from .models import Note
from django.http import HttpResponse
from .forms import NoteForm

# Create your views here.
def note_list(request):
    """
    View to display a list of all notes.

    :param request: HTTP request object.
    :return: Rendered template with a list of notes.
    """
    notes = Note.objects.all()
    return render(request, "notes/note_list.html", {"notes": notes})

def note_detail(request, pk):
    """
    View to display details of a specific note.

    :param request: HTTP request object.
    :param pk: Primary key of the note.
    :return: Rendered template with details of the specified note.
    """
    note = get_object_or_404(Note, pk=pk)
    return render(request, "notes/note_detail.html", {"note": note})

def note_create(request):
    """
    View to create a new note.

    :param request: HTTP request object.
    :return: Rendered template for creating a new note.
    """
    if request.method == "POST":

        form = NoteForm(request.POST)

        if form.is_valid():

            title = form.cleaned_data['title']
            content = form.cleaned_data['content']

            note = Note.objects.create(
                title=title,
                content=content
            )

            return redirect("note_detail", pk=note.pk)

    else:
        form = NoteForm()

    return render(
        request,
        "notes/note_form.html",
        {"form": form}
    )


def note_update(request, pk):
    """
    View to update an existing note.
    """
    # Retrieve the existing note or return a 404 error.
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":

        # Bind submitted data to the existing note.
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            note = form.save(commit=False)
            # Save the updated note.
            note.save()

            # Redirect to the updated note's detail page.
            return redirect("note_list")

    else:
        # Populate the form with the existing note's information.
        form = NoteForm(instance=note)

    return render(
        request,
        "notes/note_form.html",
        {
            "form": form
        }
    )


def note_delete(request, pk):
    """
    View to delete an existing note.

    :param request: HTTP request object.
    :param pk: Primary key of the note to be deleted.
    :return: Redirects to the note list view after deletion.
    """
    
    note = get_object_or_404(Note, pk=pk)
    note.delete()
    return redirect("note_list")
    return render(request, "notes/note_confirm_delete.html", {"note": note})