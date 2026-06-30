from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from .models import ToDo

def todo_list(request):
    tasks = ToDo.objects.all()
    return render(request, "index.html", {"tasks": tasks})


from django.shortcuts import render, redirect
from .models import ToDo

def add_task(request):
    if request.method == "POST":
        ToDo.objects.create(
            title=request.POST["title"],
            description=request.POST["description"],
            due_date=request.POST["due_date"],
            status=request.POST["status"],
        )
        return redirect("todo_list")

    return render(request, "add_task.html")


from django.shortcuts import render, redirect, get_object_or_404
from .models import ToDo

def edit_task(request, id):
    task = get_object_or_404(ToDo, id=id)

    if request.method == "POST":
        task.title = request.POST["title"]
        task.description = request.POST["description"]
        task.due_date = request.POST["due_date"]
        task.status = request.POST["status"]
        task.save()
        return redirect("todo_list")

    return render(request, "edit_task.html", {"task": task})


from django.shortcuts import redirect, get_object_or_404
from .models import ToDo

def delete_task(request, id):
    task = get_object_or_404(ToDo, id=id)
    task.delete()
    return redirect("todo_list")



