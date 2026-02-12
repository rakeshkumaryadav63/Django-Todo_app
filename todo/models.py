from django.db import models


class TodoList(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title


class Task(models.Model):
    todo_list = models.ForeignKey(
        TodoList,
        related_name="tasks",
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title
