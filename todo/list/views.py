from django.shortcuts import render, get_object_or_404
from .forms import CustomUserCreationForm
from django.views import generic
from django.urls import reverse_lazy, reverse
from .models import Task, CustomUser
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from .forms import CustomUserChangeForm, TaskCreateUpdateForm
from django.http import Http404

# Create your views here.
def index(request):
    num_tasks = Task.objects.all().count()
    num_completed = Task.objects.filter(status='c').count()
    num_in_progress = Task.objects.filter(status='ip').count()

    context = {
        'num_tasks': num_tasks,
        'num_completed': num_completed,
        'num_in_progress': num_in_progress,
    }

    return render(request, 'index.html', context=context)

@login_required
def search(request):
    query = request.GET.get('query')
    tasks = Task.objects.filter(
        Q(user=request.user) & (Q(title__icontains=query) | Q(description__icontains=query))
    )
    context = {'tasks': tasks, 'query': query}
    return render(request, 'search.html', context=context)

@login_required
def task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    if task.user != request.user:
        raise Http404("Task not found")
    return render(request, 'task.html', {'task': task})

class TaskListView(LoginRequiredMixin, generic.ListView):
    model = Task
    template_name = 'tasks.html'
    context_object_name = 'tasks'
    paginate_by = 4

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by('-date_created')


class SignUpView(generic.CreateView):
    form_class = CustomUserCreationForm
    template_name = "signup.html"
    success_url = reverse_lazy("login")

class ProfileUpdateView(LoginRequiredMixin, generic.UpdateView):
    form_class = CustomUserChangeForm
    template_name = "profile.html"
    success_url = reverse_lazy('profile')

    def get_object(self, queryset=None):
        return self.request.user

class TaskCreateView(LoginRequiredMixin, generic.CreateView):
    model = Task
    form_class = TaskCreateUpdateForm
    template_name = 'task_form.html'
    success_url = reverse_lazy('tasks')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class TaskUpdateView(LoginRequiredMixin, UserPassesTestMixin, generic.UpdateView):
    model = Task
    form_class = TaskCreateUpdateForm
    template_name = 'task_form.html'
    success_url = reverse_lazy('tasks')

    def test_func(self):
        task = self.get_object()
        return task.user == self.request.user

    def get_success_url(self):
        return reverse("task", kwargs={"task_id": self.object.pk})

class TaskDeleteView(LoginRequiredMixin, UserPassesTestMixin, generic.DeleteView):
    model = Task
    template_name = 'task_delete.html'
    context_object_name = 'task'
    success_url = reverse_lazy('tasks')

    def test_func(self):
        task = self.get_object()
        return task.user == self.request.user
