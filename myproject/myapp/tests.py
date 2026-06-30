from django.test import TestCase
from django.urls import reverse
from .models import ToDo
import datetime

class ToDoViewsTestCase(TestCase):
    def setUp(self):
        self.task1 = ToDo.objects.create(
            title="Test Task 1",
            description="First task description",
            due_date=datetime.date(2026, 7, 5),
            status="Pending"
        )
        self.task2 = ToDo.objects.create(
            title="Test Task 2",
            description="Second task description",
            due_date=datetime.date(2026, 7, 10),
            status="Completed"
        )

    def test_todo_list_view(self):
        response = self.client.get(reverse("todo_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "index.html")
        self.assertContains(response, "Test Task 1")
        self.assertContains(response, "Test Task 2")

    def test_add_task_view_get(self):
        response = self.client.get(reverse("add_task"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "add_task.html")

    def test_add_task_view_post(self):
        response = self.client.post(reverse("add_task"), {
            "title": "New Task",
            "description": "New description",
            "due_date": "2026-07-20",
            "status": "Pending"
        })
        self.assertRedirects(response, reverse("todo_list"))
        self.assertTrue(ToDo.objects.filter(title="New Task").exists())

    def test_edit_task_view_get(self):
        response = self.client.get(reverse("edit_task", args=[self.task1.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "edit_task.html")
        self.assertContains(response, self.task1.title)

    def test_edit_task_view_post(self):
        response = self.client.post(reverse("edit_task", args=[self.task1.id]), {
            "title": "Updated Task 1",
            "description": "Updated description",
            "due_date": "2026-07-06",
            "status": "Completed"
        })
        self.assertRedirects(response, reverse("todo_list"))
        self.task1.refresh_from_db()
        self.assertEqual(self.task1.title, "Updated Task 1")
        self.assertEqual(self.task1.status, "Completed")

    def test_delete_task_view(self):
        response = self.client.post(reverse("delete_task", args=[self.task2.id]))
        self.assertRedirects(response, reverse("todo_list"))
        self.assertFalse(ToDo.objects.filter(id=self.task2.id).exists())
