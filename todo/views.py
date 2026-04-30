from django.shortcuts import render, redirect
from .models import Task

def index(request):
    tasks = Task.objects.all()

    if request.method == "POST":
        title = request.POST.get("title")
        due_date = request.POST.get("due_date")

        if title:
            Task.objects.create(
                title=title,
                due_date=due_date if due_date else None
            )
        return redirect("/")

    return render(request, "todo/index.html", {"tasks": tasks})


def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect("/")


def delete_task(request, task_id):
    Task.objects.get(id=task_id).delete()
    return redirect("/")