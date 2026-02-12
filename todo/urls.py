from django.urls import path
from . import views

app_name = "todo"

urlpatterns = [
    path("", views.TodoListView.as_view(), name="list"),
    path("create-list/", views.TodoCreateView.as_view(), name="create_list"),

    path("<int:pk>/", views.TaskListView.as_view(), name="tasks"),
    path("<int:pk>/add-task/", views.TaskCreateView.as_view(), name="add_task"),
    path("task/<int:pk>/update/", views.TaskUpdateView.as_view(), name="update_task"),
    path("task/<int:pk>/delete/", views.TaskDeleteView.as_view(), name="delete_task"),
    path("list/<int:pk>/delete/", 
     views.TodoListDeleteView.as_view(),
     name="todo-delete"),
]
