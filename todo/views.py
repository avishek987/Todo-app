from django.shortcuts import render, redirect
from .models import Task
from datetime import date

def index(request):
    tasks = Task.objects.all()

    # 🔍 Search
    search_query = request.GET.get("search")
    if search_query:
        tasks = tasks.filter(title__icontains=search_query)

    # 📊 Filter
    filter_status = request.GET.get("filter")
    if filter_status == "completed":
        tasks = tasks.filter(completed=True)
    elif filter_status == "pending":
        tasks = tasks.filter(completed=False)

    # ➕ Add task
    if request.method == "POST":
        title = request.POST.get("title")
        priority = request.POST.get("priority")
        due_date = request.POST.get("due_date")

        Task.objects.create(
            title=title,
            priority=priority,
            due_date=due_date if due_date else None
        )
        return redirect("/")

    # ✅ CORRECT return (inside function)
    return render(request, "todo/index.html", {
        "tasks": tasks,
        "today": date.today()
    })


def toggle_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect("/")


def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect("/")