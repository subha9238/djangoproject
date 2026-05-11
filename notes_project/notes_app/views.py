from django.shortcuts import render, redirect
from .models import Note


def home(request):
    notes = Note.objects.all()
    return render(request, 'home.html', {'notes': notes})


def add_note(request):

    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']

        Note.objects.create(
            title=title,
            content=content
        )

        return redirect('home')

    return render(request, 'add_note.html')


def delete_note(request, note_id):

    note = Note.objects.get(id=note_id)
    note.delete()

    return redirect('home')