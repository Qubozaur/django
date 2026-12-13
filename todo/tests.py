from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskViewsTests(TestCase):
    def test_list_page_loads(self):
        response = self.client.get(reverse("todo:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Brak zadan")

    def test_add_task(self):
        self.client.post(reverse("todo:list"), {"title": "Kupic mleko"})
        self.assertTrue(Task.objects.filter(title="Kupic mleko").exists())

    def test_empty_title_is_rejected(self):
        self.client.post(reverse("todo:list"), {"title": ""})
        self.assertEqual(Task.objects.count(), 0)

    def test_toggle_task(self):
        task = Task.objects.create(title="Test")
        self.client.post(reverse("todo:toggle", args=[task.pk]))
        task.refresh_from_db()
        self.assertTrue(task.done)

    def test_delete_task(self):
        task = Task.objects.create(title="Test")
        self.client.post(reverse("todo:delete", args=[task.pk]))
        self.assertFalse(Task.objects.exists())

    def test_toggle_requires_post(self):
        task = Task.objects.create(title="Test")
        response = self.client.get(reverse("todo:toggle", args=[task.pk]))
        self.assertEqual(response.status_code, 405)
