from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm
from django.views import View
# Create your views here.

def home(request):
    return render(request, 'tasks/home.html')


class TaskListView(View):
    template_name = 'tasks/task_list.html'

    def get(self, request):
        tasks = Task.objects.all().order_by('-created_at')
        return render(request, self.template_name, {'tasks': tasks})


class TaskDetailView(View):
    template_name = 'tasks/task_detail.html'

    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        return render(request, self.template_name, {'task': task})

  
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})

class TaskUpdateView(View):
    template_name = 'tasks/task_form.html'

    def get_task(self, pk):
        return get_object_or_404(Task, pk=pk)

    def get(self, request, pk):
        task = self.get_task(pk)
        form = TaskForm(instance=task)
        return render(request, self.template_name, {'form': form})

    def post(self, request, pk):
        task = self.get_task(pk)
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_detail', pk=task.pk)
        return render(request, self.template_name, {'form': form})