from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import TodoList, Task


class TodoListView(ListView):
    model = TodoList
    template_name = "todo/todo_list.html"
    context_object_name = "lists"


class TodoCreateView(CreateView):
    model = TodoList
    fields = ["title"]
    template_name = "todo/form.html"
    success_url = reverse_lazy("todo:list")


class TaskListView(ListView):
    model = Task
    template_name = "todo/task_list.html"
    context_object_name = "tasks"

    def get_queryset(self):
        return Task.objects.filter(todo_list_id=self.kwargs["pk"])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["list_id"] = self.kwargs["pk"]
        return context


class TaskCreateView(CreateView):
    model = Task
    fields = ["title", "completed"]
    template_name = "todo/form.html"

    def form_valid(self, form):
        form.instance.todo_list_id = self.kwargs["pk"]
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("todo:tasks", kwargs={"pk": self.kwargs["pk"]})


class TaskUpdateView(UpdateView):
    model = Task
    fields = ["title", "completed"]
    template_name = "todo/form.html"

    def get_success_url(self):
        return reverse_lazy("todo:tasks", kwargs={"pk": self.object.todo_list.id})


class TaskDeleteView(DeleteView):
    model = Task
    template_name = "todo/confirm_delete.html"

    def get_success_url(self):
        return reverse_lazy("todo:tasks", kwargs={"pk": self.object.todo_list.id})


from django.views.generic import DeleteView
from django.urls import reverse_lazy
from .models import TodoList

class TodoListDeleteView(DeleteView):
    model = TodoList
    template_name = "todo/todo_confirm_delete.html"
    success_url = reverse_lazy("todo:list")
